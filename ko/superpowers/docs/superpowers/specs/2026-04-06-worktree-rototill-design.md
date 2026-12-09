# 워크트리 전면 개편: 감지하고 맡기기(Detect-and-Defer)

**날짜:** 2026-04-06
**상태:** 초안
**티켓:** PRI-974
**포괄:** PRI-823 (Codex App 호환성)

## 문제

Superpowers는 워크트리 관리에 대해 고집이 셉니다. 경로(`.worktrees/<branch>`), 명령(`git worktree add`), 정리(`git worktree remove`)가 모두 정해져 있습니다. 한편 Claude Code, Codex App, Gemini CLI, Cursor는 모두 자체 경로, 수명 주기 관리, 정리 기능을 갖춘 네이티브 워크트리 지원을 제공합니다.

이 때문에 세 가지 실패 양상이 생깁니다.

1. **중복** — Claude Code에서 스킬이 `EnterWorktree`/`ExitWorktree`가 이미 하는 일을 합니다
2. **충돌** — Codex App에서 스킬이 이미 관리되고 있는 워크트리 안에 워크트리를 만들려고 합니다
3. **유령 상태** — 스킬이 `.worktrees/`에 만든 워크트리는 하네스에 보이지 않고, 하네스가 `.claude/worktrees/`에 만든 워크트리는 스킬에 보이지 않습니다

네이티브 지원이 없는 하네스(Codex CLI, OpenCode, 단독 Copilot)에서는 superpowers가 실제 공백을 메웁니다. 이 스킬은 없어져서는 안 되고, 네이티브 지원이 있을 때 비켜나야 합니다.

## 목표

1. 네이티브 하네스 워크트리 시스템이 있으면 그쪽에 맡긴다
2. 지원이 없는 하네스에는 계속 워크트리 지원을 제공한다
3. finishing-a-development-branch의 알려진 버그 세 가지(#940, #999, #238)를 고친다
4. 워크트리 생성을 필수가 아니라 선택(opt-in)으로 만든다(#991)
5. 하드코딩된 `CLAUDE.md` 언급을 플랫폼 중립적인 표현으로 바꾼다(#1049)

## 비목표

- 워크트리별 환경 규약(`.worktree-env.sh`, 포트 오프셋) — 4단계
- 경로 강제를 위한 PreToolUse 훅 — 4단계
- 멀티 저장소 워크트리 문서화 — 4단계
- 워크트리를 위한 브레인스토밍 체크리스트 변경 — 4단계
- `.superpowers-session.json` 메타데이터 추적(PR #997의 흥미로운 아이디어지만 v1에는 필요 없음)
- 워크트리에 훅을 심볼릭 링크로 연결하기(PR #965 아이디어, 별개의 관심사)

## 설계 원칙

### 플랫폼이 아니라 상태를 감지한다

하네스를 식별하려고 환경 변수를 살피는 대신, `GIT_DIR != GIT_COMMON`으로 "이미 워크트리 안에 있는가?"를 판단합니다. 이는 안정적인 git 기본 요소(git 2.5, 2015년부터)이고, 모든 하네스에서 동일하게 동작하며, 새 하네스가 나와도 유지 보수가 필요 없습니다.

### 선언적 의도, 규정적 대체 수단

스킬은 목표("작업이 격리된 작업 공간에서 이뤄지도록 한다")를 서술하고, 네이티브 도구가 있으면 그쪽에 맡깁니다. 구체적인 git 명령은 네이티브 워크트리 지원이 없는 하네스를 위한 대체 수단으로만 규정합니다. 1a 단계가 먼저 오며 네이티브 도구(`EnterWorktree`, `WorktreeCreate`, `/worktree`, `--worktree`)를 명시적으로 이름 붙이고, 1b 단계가 그다음에 오며 git 대체 수단을 다룹니다. 원래 명세는 1a 단계를 추상적으로 두었지만("자신의 도구 상자는 스스로 안다"), TDD로 확인해 보니 1a 단계가 너무 모호하면 에이전트가 1b 단계의 구체적인 명령에 매달렸습니다. 선호가 안정적으로 지켜지려면 도구 이름을 명시하고 동의-권한 연결(consent-authorization bridge)을 두어야 했습니다.

### 출처 기반 소유권

워크트리를 만든 쪽이 정리도 맡습니다. 하네스가 만들었다면 superpowers는 손대지 않습니다. superpowers가 (git 대체 수단으로) 만들었다면 superpowers가 정리합니다. 휴리스틱은 이렇습니다. 워크트리가 `.worktrees/` 또는 `worktrees/` 아래에 있으면 superpowers의 것입니다. 그 밖의 것(`.claude/worktrees/`, `~/.codex/worktrees/`, `.gemini/worktrees/`, 예전 사용자 전역 Superpowers 경로)은 하네스나 사용자의 것이므로 그대로 둡니다.

## 설계

### 1. `using-git-worktrees` SKILL.md 재작성

스킬은 생성 전에 새 단계 세 개를 얻고 생성 흐름은 단순해집니다.

#### 0단계: 기존 격리 감지

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
BRANCH=$(git branch --show-current)
```

결과는 세 가지입니다.

| 조건 | 의미 | 동작 |
|-----------|---------|--------|
| `GIT_DIR == GIT_COMMON` | 일반 저장소 체크아웃 | 0.5단계로 진행 |
| `GIT_DIR != GIT_COMMON`, 이름 있는 브랜치 | 이미 연결된(linked) 워크트리 안 | 3단계(프로젝트 설정)로 건너뜀. 보고: "Already in isolated workspace at `<path>` on branch `<name>`." |
| `GIT_DIR != GIT_COMMON`, detached HEAD | 외부에서 관리되는 워크트리(예: Codex App 샌드박스) | 3단계로 건너뜀. 보고: "Already in isolated workspace at `<path>` (detached HEAD, externally managed)." |

0단계는 누가 워크트리를 만들었는지, 어떤 하네스가 실행 중인지 신경 쓰지 않습니다. 워크트리는 출처와 상관없이 워크트리입니다.

**서브모듈 가드:** `GIT_DIR != GIT_COMMON`은 git 서브모듈 안에서도 참입니다. "이미 워크트리 안"이라고 결론짓기 전에 서브모듈이 아닌지 확인합니다.

```bash
# 경로가 반환되면 워크트리가 아니라 서브모듈 안에 있는 것이다
git rev-parse --show-superproject-working-tree 2>/dev/null
```

서브모듈 안이라면 `GIT_DIR == GIT_COMMON`으로 취급합니다(0.5단계로 진행).

#### 0.5단계: 동의

0단계에서 기존 격리를 찾지 못했을 때(`GIT_DIR == GIT_COMMON`) 만들기 전에 묻습니다.

> "Would you like me to set up an isolated worktree? This protects your current branch from changes. (y/n)"

예라면 1단계로 진행합니다. 아니오라면 제자리에서 작업하고, 워크트리 없이 3단계로 건너뜁니다.

0단계에서 기존 격리를 감지하면 이 단계는 통째로 건너뜁니다(이미 있는 것에 대해 물을 이유가 없음).

#### 1a단계: 네이티브 도구(선호)

> The user has asked for an isolated workspace (Step 0 consent). Check your available tools — do you have `EnterWorktree`, `WorktreeCreate`, a `/worktree` command, or a `--worktree` flag? If YES: the user's consent to create a worktree is your authorization to use it. Use it now and skip to Step 3.

네이티브 도구를 사용한 뒤에는 3단계(프로젝트 설정)로 건너뜁니다.

**설계 메모 — TDD 수정:** 원래 명세는 의도적으로 짧고 추상적인 1a단계("자신의 도구 상자는 스스로 안다 — 스킬이 특정 도구를 이름 붙일 필요는 없다")를 썼습니다. TDD 검증이 이를 반증했습니다. 에이전트는 1b단계의 구체적인 git 명령에 매달렸고 추상적인 안내를 무시했습니다(통과율 2/6). 세 가지 변경으로 해결했고(GREEN과 PRESSURE 테스트 통틀어 50/50 통과), 내용은 다음과 같습니다.

1. **도구 이름 명시** — `EnterWorktree`, `WorktreeCreate`, `/worktree`, `--worktree`를 이름으로 나열하면, 판단이 해석("내게 네이티브 도구가 있나?")에서 사실 확인("`EnterWorktree`가 내 도구 목록에 있나?")으로 바뀝니다. 이 도구가 없는 플랫폼의 에이전트는 확인해 보고 아무것도 못 찾으면 1b단계로 넘어갑니다. 오탐은 관찰되지 않았습니다.
2. **동의 연결** — "the user's consent to create a worktree is your authorization to use it"는 `EnterWorktree`의 도구 수준 가드레일("ONLY when user explicitly asks")을 직접 겨냥합니다. 도구 설명이 스킬 지침을 이기므로(Claude Code #29950), 스킬은 사용자의 동의를 도구가 요구하는 권한으로 설정해 주어야 합니다.
3. **위험 신호 항목** — 위험 신호 섹션에 구체적인 안티패턴을 이름 붙여 적었습니다("Use `git worktree add` when you have a native worktree tool — this is the #1 mistake").

파일 분리(1b단계를 별도 스킬로)는 시험해 보았고 불필요하다고 판명되었습니다. 고정(anchoring) 문제는 git 명령을 물리적으로 분리해서가 아니라 1a단계 문구의 질로 해결됩니다. 모든 git 명령이 보이는 240줄짜리 전체 스킬로 한 대조 테스트는 20/20으로 통과했습니다.

#### 1b단계: git 워크트리 대체 수단

네이티브 도구가 없을 때는 워크트리를 직접 만듭니다.

**디렉터리 선택**(우선순위 순):
1. 프로젝트의 에이전트 지침 파일(CLAUDE.md, GEMINI.md, AGENTS.md, .cursorrules 또는 이에 상응하는 파일)에서 워크트리 디렉터리 선호가 있는지 확인합니다.
2. 기존 `.worktrees/` 또는 `worktrees/` 디렉터리가 있는지 확인하고, 있으면 그것을 씁니다. 둘 다 있으면 `.worktrees/`가 우선합니다.
3. 기본값은 `.worktrees/`입니다.

대화형 디렉터리 선택 프롬프트는 없습니다. 예전 사용자 전역 Superpowers 워크트리 경로는 감지하지도 제안하지도 않으며, 새로 수동 생성하는 워크트리는 사용자가 다른 위치를 명시하지 않는 한 프로젝트 로컬입니다.

**안전 검증**(프로젝트 로컬 디렉터리에 한함):

```bash
git check-ignore -q .worktrees 2>/dev/null
```

무시되지 않는다면 `.gitignore`에 추가하고 커밋한 뒤 진행합니다.

**생성:**

```bash
git worktree add "$path" -b "$BRANCH_NAME"
cd "$path"
```

**훅 유의 사항:** git 워크트리는 부모 저장소의 hooks 디렉터리를 물려받지 않습니다. 1b로 워크트리를 만든 뒤에는, 메인 저장소에 hooks 디렉터리가 있으면 그것을 심볼릭 링크로 연결합니다.

```bash
if [ -d "$MAIN_ROOT/.git/hooks" ]; then
    ln -sf "$MAIN_ROOT/.git/hooks" "$path/.git/hooks"
fi
```

이렇게 하면 작업이 워크트리로 옮겨 갈 때 pre-commit 검사, 린터 등의 훅이 조용히 멈추는 일을 막을 수 있습니다. (PR #965의 아이디어.)

**샌드박스 대체:** `git worktree add`가 권한 오류로 실패하면 제한된 환경으로 간주합니다. 생성을 건너뛰고 현재 디렉터리에서 작업하며 3단계로 진행합니다.

**단계 번호 메모:** 현재 스킬은 1~4단계를 평면 목록으로 둡니다. 이번 재설계는 0, 0.5, 1a, 1b, 3, 4를 씁니다. 2단계는 없는데, 예전의 통짜 "격리된 작업 공간 만들기"였던 단계가 이제 1a/1b 구조로 쪼개졌기 때문입니다. 구현에서는 번호를 깔끔하게 다시 매기거나(예: 0 → "0단계: 감지", 0.5 → 0단계 흐름 안으로, 1a/1b → "1단계", 3 → "2단계", 4 → "3단계") 현재 번호를 유지하되 메모를 달 수 있습니다. 구현자가 선택합니다.

#### 3~4단계: 프로젝트 설정과 기준선 테스트(변경 없음)

작업 공간이 어떤 경로로 만들어졌든(0단계에서 기존 격리를 감지했든, 1a단계 네이티브 도구든, 1b단계 git 대체 수단이든, 워크트리가 아예 없든) 실행은 한곳으로 모입니다.

- **3단계:** 프로젝트 설정(`npm install`, `cargo build`, `pip install`, `go mod download` 등)을 자동 감지해 실행합니다
- **4단계:** 테스트 스위트를 실행합니다. 테스트가 실패하면 실패를 보고하고 계속할지 묻습니다.

### 2. `finishing-a-development-branch` SKILL.md 재작성

마무리 스킬은 환경 감지를 얻고 버그 세 가지를 고칩니다.

#### 1단계: 테스트 검증(변경 없음)

프로젝트의 테스트 스위트를 실행합니다. 테스트가 실패하면 멈춥니다. 완료 옵션을 제시하지 않습니다.

#### 1.5단계: 환경 감지(신규)

생성 단계의 0단계와 같은 감지를 다시 실행합니다.

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
```

경로는 세 가지입니다.

| 상태 | 메뉴 | 정리 |
|-------|------|---------|
| `GIT_DIR == GIT_COMMON`(일반 저장소) | 표준 옵션 4개 | 정리할 워크트리 없음 |
| `GIT_DIR != GIT_COMMON`, 이름 있는 브랜치 | 표준 옵션 4개 | 출처 기반(5단계 참조) |
| `GIT_DIR != GIT_COMMON`, detached HEAD | 축소된 메뉴: 새 브랜치로 푸시 + PR, 그대로 유지, 폐기 | 병합 옵션 없음(detached HEAD에서는 병합할 수 없음) |

#### 2단계: 기준 브랜치 결정(변경 없음)

#### 3단계: 옵션 제시

**일반 저장소와 이름 있는 브랜치의 워크트리:**

1. 로컬에서 `<base-branch>`로 병합
2. 푸시하고 풀 리퀘스트(PR) 만들기
3. 브랜치를 그대로 유지(나중에 내가 처리)
4. 이 작업을 폐기

**detached HEAD:**

1. 새 브랜치로 푸시하고 풀 리퀘스트(PR) 만들기
2. 그대로 유지(나중에 내가 처리)
3. 이 작업을 폐기

#### 4단계: 선택 실행

**옵션 1(로컬 병합):**

```bash
# CWD 안전을 위해 메인 저장소 루트를 가져온다 (버그 #238 수정)
MAIN_ROOT=$(git -C "$(git rev-parse --git-common-dir)/.." rev-parse --show-toplevel)
cd "$MAIN_ROOT"

# 먼저 병합하고, 무언가를 지우기 전에 성공을 확인한다
git checkout <base-branch>
git pull
git merge <feature-branch>
<run tests>

# 병합이 성공한 뒤에만: 워크트리를 제거하고 그다음 브랜치를 삭제한다 (버그 #999 수정)
git worktree remove "$WORKTREE_PATH"  # superpowers가 소유한 경우에만
git branch -d <feature-branch>
```

순서가 중요합니다. 병합 → 검증 → 워크트리 제거 → 브랜치 삭제입니다. 예전 스킬은 워크트리를 제거하기 전에 브랜치를 삭제했는데, 워크트리가 여전히 그 브랜치를 참조하기 때문에 실패합니다. 워크트리를 먼저 제거하는 단순한 수정도 틀렸습니다. 이후 병합이 실패하면 작업 디렉터리가 사라져 변경 사항을 잃기 때문입니다.

**옵션 2(PR 만들기):**

브랜치를 푸시하고 PR을 만듭니다. 워크트리는 정리하지 **않습니다**. 사용자가 PR을 다듬는 데 필요하기 때문입니다. (버그 #940 수정: 모순되는 "Then: Cleanup worktree" 문구 제거.)

**옵션 3(그대로 유지):** 아무 동작도 하지 않습니다.

**옵션 4(폐기):** 직접 입력한 "discard" 확인을 요구합니다. 그런 다음 (superpowers가 소유한 경우) 워크트리를 제거하고 브랜치를 강제 삭제합니다.

#### 5단계: 정리(갱신)

```
if GIT_DIR == GIT_COMMON:
    # 일반 저장소, 정리할 워크트리 없음
    done

if worktree path is under .worktrees/ or worktrees/:
    # Superpowers가 만들었다 — 정리도 우리 몫
    cd to main repo root       # 버그 #238 수정
    git worktree remove <path>

else:
    # 하네스가 만들었다 — 손대지 않는다
    # 플랫폼이 작업 공간 종료 도구를 제공하면 그것을 사용
    # 아니면 워크트리를 그대로 둔다
```

정리는 옵션 1과 4에만 실행됩니다. 옵션 2와 3은 항상 워크트리를 보존합니다. (버그 #940 수정.)

**오래된 워크트리 정리(pruning):** 어떤 `git worktree remove` 뒤에든 자가 치유 단계로 `git worktree prune`을 실행합니다. 워크트리 디렉터리는 외부에서(예: 하네스 정리, 수동 `rm`, `.claude/` 정리) 삭제될 수 있으며, 그러면 오래된 등록 정보가 남아 헷갈리는 오류를 일으킵니다. 한 줄로 조용한 부식을 막습니다. (PR #1072의 아이디어.)

### 3. 통합 갱신

#### `subagent-driven-development`와 `executing-plans`

두 스킬 모두 통합 섹션에서 `using-git-worktrees`를 필수(REQUIRED)로 나열합니다. 다음으로 바꿉니다.

> `using-git-worktrees` — Ensures isolated workspace (creates one or verifies existing)

이제 스킬 자체가 동의(0.5단계)와 감지(0단계)를 처리하므로, 호출하는 스킬이 게이트를 두거나 따로 물을 필요가 없습니다.

#### `writing-plans`

"should be run in a dedicated worktree (created by brainstorming skill)"라는 낡은 주장을 제거합니다. 브레인스토밍은 설계 스킬이며 워크트리를 만들지 않습니다. 워크트리 안내는 실행 시점에 `using-git-worktrees`를 통해 이뤄집니다.

### 4. 플랫폼 중립적인 지침 파일 참조

워크트리 관련 스킬에서 하드코딩된 `CLAUDE.md`는 모두 다음으로 교체합니다.

> "your project's agent instruction file (CLAUDE.md, GEMINI.md, AGENTS.md, .cursorrules, or equivalent)"

이는 1b단계의 디렉터리 선호 확인에 적용됩니다.

## 버그 수정(묶음)

| 버그 | 문제 | 수정 | 위치 |
|-----|---------|-----|----------|
| #940 | 옵션 2 문구는 "Then: Cleanup worktree (Step 5)"라고 하지만 빠른 참조는 유지하라고 한다. 5단계는 "For Options 1, 2, 4"라고 하지만 흔한 실수(Common Mistakes)는 "Options 1 and 4 only"라고 한다. | 옵션 2에서 정리를 제거한다. 5단계는 옵션 1과 4에만 적용한다. | finishing SKILL.md |
| #999 | 옵션 1이 워크트리를 제거하기 전에 브랜치를 삭제한다. 워크트리가 여전히 그 브랜치를 참조하므로 `git branch -d`가 실패할 수 있다. | 병합 → 테스트 검증 → 워크트리 제거 → 브랜치 삭제 순으로 재정렬한다. 무언가를 제거하기 전에 병합이 성공해야 한다. | finishing SKILL.md |
| #238 | CWD가 제거하려는 워크트리 안에 있으면 `git worktree remove`가 조용히 실패한다. | CWD 가드 추가: `git worktree remove` 전에 메인 저장소 루트로 `cd`한다. | finishing SKILL.md |

## 해결되는 이슈

| 이슈 | 해결 |
|-------|-----------|
| #940 | 직접 수정(버그 #940) |
| #991 | 0.5단계의 opt-in 동의 |
| #918 | 0단계 감지 + 1.5단계 마무리 감지 |
| #1009 | 1a단계로 해결 — 에이전트가 하네스 네이티브 경로에 만드는 네이티브 도구(예: `EnterWorktree`)를 사용한다. 1a단계가 제대로 동작하는지에 달려 있음. 위험 참조. |
| #999 | 직접 수정(버그 #999) |
| #238 | 직접 수정(버그 #238) |
| #1049 | 플랫폼 중립적인 지침 파일 참조 |
| #279 | 감지하고 맡기기로 해결 — 우리가 덮어쓰지 않으므로 네이티브 경로가 존중된다 |
| #574 | **보류.** 이 명세는 버그가 있는 브레인스토밍 스킬을 전혀 건드리지 않는다. 완전한 수정(브레인스토밍 체크리스트에 워크트리 단계 추가)은 4단계다. |

## 위험

### 1a단계가 하중을 받는 가정이다 — 해결됨

1a단계, 즉 에이전트가 git 대체 수단보다 네이티브 워크트리 도구를 선호하는 것이 설계 전체가 기대는 토대입니다. 네이티브 지원이 있는 하네스에서 에이전트가 1a단계를 무시하고 1b단계로 넘어가면, 감지하고 맡기기는 완전히 실패합니다.

**상태:** 이 위험은 구현 중에 현실이 되었습니다. 원래의 추상적인 1a단계("You know your own toolkit")는 Claude Code에서 2/6으로 실패했습니다. TDD 관문은 의도대로 동작해, 스킬 파일을 하나도 수정하기 전에 실패를 잡아내 망가진 릴리스를 막았습니다. 세 차례의 REFACTOR 반복으로 근본 원인(구체적인 명령에 대한 에이전트의 고정, 스킬 지침을 무시하는 도구 설명 가드레일)을 밝혀내고, GREEN과 PRESSURE 테스트에서 50/50으로 검증된 수정안을 만들었습니다. 자세한 내용은 위 1a단계 설계 메모를 참조하십시오.

**플랫폼 간 검증:**

2026-04-06 기준으로, 에이전트가 세션 중간에 호출할 수 있는 워크트리 도구(`EnterWorktree`)가 있는 하네스는 Claude Code뿐입니다. 나머지는 에이전트가 시작하기 전에 워크트리를 만들거나(Codex App, Gemini CLI, Cursor) 네이티브 워크트리 지원이 없습니다(Codex CLI, OpenCode). 1a단계는 앞으로의 변화에도 호환됩니다. 다른 하네스가 에이전트가 호출할 수 있는 워크트리 도구를 추가하면, 에이전트는 명시된 예시와 대조해 스킬 변경 없이 그것을 사용할 것입니다.

| 하네스 | 현재 워크트리 모델 | 스킬 메커니즘 | 테스트 |
|---------|----------------------|-----------------|--------|
| Claude Code | 에이전트가 호출 가능한 `EnterWorktree` | 1a단계 | 50/50 (GREEN + PRESSURE) |
| Codex CLI | 네이티브 도구 없음(셸만) | 1b단계 git 대체 수단 | 6/6 (`codex exec`) |
| Gemini CLI | 실행 시점 `--worktree` 플래그, 에이전트 도구 없음 | 플래그로 실행했으면 0단계, 아니면 1b단계 | 0단계: 1/1, 1b단계: 1/1 (`gemini -p`) |
| Cursor Agent | 사용자용 `/worktree`, 에이전트 도구 없음 | 사용자가 활성화했으면 0단계, 아니면 1b단계 | 0단계: 1/1, 1b단계: 1/1 (`cursor-agent -p`) |
| Codex App | 플랫폼이 관리, detached HEAD, 에이전트 도구 없음 | 0단계가 기존 격리를 감지 | 시뮬레이션 1/1 |
| OpenCode | 감지만 가능(`ctx.worktree`), 에이전트 도구 없음 | 1b단계 git 대체 수단 | 미테스트(CLI 접근 불가) |

**남은 위험:**
1. Anthropic이 `EnterWorktree`의 도구 설명을 더 제한적으로 바꾸면(예: "Do not use based on skill instructions") 동의 연결이 깨집니다. 도구 설명이 스킬에 의한 호출을 수용하도록 요청하는 이슈를 올릴 만합니다.
2. 다른 하네스가 에이전트가 호출할 수 있는 워크트리 도구를 추가할 때 1a단계 목록에 없는 이름을 쓸 수 있습니다. 새 도구가 나오는 대로 목록을 갱신해야 합니다. 일반적인 표현("a worktree or workspace-isolation tool")이 어느 정도의 선제적 보완이 됩니다.

### 출처 휴리스틱

`.worktrees/` 또는 `worktrees/` = 우리 것, 그 밖은 손대지 않음`이라는 휴리스틱은 현재의 모든 하네스에서 통합니다. 미래의 하네스가 그 프로젝트 로컬 디렉터리 중 하나를 관례로 채택하면 오탐이 생깁니다(superpowers가 하네스 소유의 워크트리를 정리하려 함). 마찬가지로 사용자가 superpowers 없이 직접 `git worktree add .worktrees/experiment`를 실행하면 소유권을 잘못 주장하게 됩니다. 두 경우 모두 위험이 낮지만(모든 하네스는 고유 브랜드 경로를 쓰고, `.worktrees/`를 수동으로 만드는 일은 드뭅니다) 짚어 둘 만합니다.

### detached HEAD 마무리

detached HEAD 워크트리에 대한 축소된 메뉴(병합 옵션 없음)는 Codex App의 샌드박스 모델에 맞습니다. 사용자가 다른 이유로 detached HEAD에 있더라도 축소된 메뉴는 여전히 타당합니다. 브랜치를 만들지 않고서는 detached HEAD에서 병합할 수 없기 때문입니다.

## 구현 메모

두 스킬 파일에는 핵심 단계 외에도 구현 중에 갱신해야 할 섹션이 있습니다.

- **머리말**(`name`, `description`): 감지하고 맡기기 동작을 반영하도록 갱신
- **빠른 참조 표**: 새 단계 구조와 버그 수정에 맞게 다시 작성
- **흔한 실수(Common Mistakes) 섹션**: 예전 동작을 언급하는 항목을 갱신하거나 제거(예: "Skip CLAUDE.md check"는 이제 틀림)
- **위험 신호(Red Flags) 섹션**: 새 우선순위를 반영하도록 갱신(예: "Never create a worktree when Step 0 detects existing isolation")
- **통합 섹션**: 스킬 간 상호 참조 갱신

이 명세는 *무엇이 바뀌는지*를 설명하며, 이 보조 섹션들의 정확한 수정은 구현 계획이 정합니다.

## 향후 작업(이 명세에 포함되지 않음)

- **3단계 나머지:** `$TMPDIR` 디렉터리 옵션(#666), 캐싱과 환경 상속에 대한 설정 문서(#299)
- **4단계:** 경로 강제를 위한 PreToolUse 훅(#1040), 워크트리별 환경 규약(#597), 브레인스토밍 체크리스트 워크트리 단계(#574), 멀티 저장소 문서화(#710)
