# Codex App 호환성: 워크트리와 마무리 스킬 적응

기존 Claude Code나 Codex CLI 동작을 깨뜨리지 않으면서, superpowers 스킬이 Codex App의 샌드박스 워크트리 환경에서 동작하게 합니다.

**티켓:** PRI-823

## 동기

Codex App은 자신이 관리하는 git 워크트리 안에서 에이전트를 실행합니다. 이 워크트리는 detached HEAD 상태이고 `$CODEX_HOME/worktrees/` 아래에 있으며, `git checkout -b`, `git push`, 네트워크 접근을 막는 Seatbelt 샌드박스가 적용됩니다. superpowers 스킬 세 가지는 git을 제약 없이 쓸 수 있다고 가정합니다. `using-git-worktrees`는 이름 있는 브랜치로 수동 워크트리를 만들고, `finishing-a-development-branch`는 브랜치 이름으로 병합/푸시/PR을 처리하며, `subagent-driven-development`는 두 가지를 모두 요구합니다.

Codex CLI(오픈 소스 터미널 도구)에는 이런 충돌이 없습니다. 내장 워크트리 관리가 없어서, 우리의 수동 워크트리 방식이 격리 공백을 메워 줍니다. 문제는 오직 Codex App에서 생깁니다.

## 실측 결과

2026-03-23에 Codex App에서 테스트했습니다.

| 작업 | workspace-write 샌드박스 | 전체 접근 샌드박스 |
|---|---|---|
| `git add` | 동작 | 동작 |
| `git commit` | 동작 | 동작 |
| `git checkout -b` | **차단됨** (`.git/refs/heads/`에 쓸 수 없음) | 동작 |
| `git push` | **차단됨** (네트워크 + `.git/refs/remotes/`) | 동작 |
| `gh pr create` | **차단됨** (네트워크) | 동작 |
| `git status/diff/log` | 동작 | 동작 |

추가로 확인한 사항:
- `spawn_agent`로 만든 보조 에이전트는 부모 스레드의 파일 시스템을 **공유**합니다 (표식 파일 테스트로 확인)
- 워크트리를 어느 브랜치에서 시작했든 App 헤더에 "Create branch" 버튼이 나타납니다
- App의 기본 마무리 흐름: Create branch → Commit 모달 → Commit and push / Commit and create PR
- `network_access = true` 설정은 macOS에서 조용히 동작하지 않습니다 (issue #10390)

## 설계: 읽기 전용 환경 감지

읽기 전용 git 명령 세 개로 부작용 없이 환경을 감지합니다.

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
BRANCH=$(git branch --show-current)
```

여기서 두 가지 신호를 얻습니다.

- **IN_LINKED_WORKTREE:** `GIT_DIR != GIT_COMMON` — 에이전트가 다른 주체(Codex App, Claude Code Agent 도구, 이전 스킬 실행, 또는 사용자)가 만든 워크트리 안에 있음
- **ON_DETACHED_HEAD:** `BRANCH`가 비어 있음 — 이름 있는 브랜치가 없음

`show-toplevel`을 확인하는 대신 `git-dir != git-common-dir`을 쓰는 이유:
- 일반 저장소에서는 두 값이 같은 `.git` 디렉터리로 해석됩니다
- 연결된(linked) 워크트리에서는 `git-dir`이 `.git/worktrees/<name>`이고 `git-common-dir`은 `.git`입니다
- 서브모듈에서는 두 값이 같습니다. `show-toplevel`이 일으킬 오탐을 피합니다
- `cd && pwd -P`로 해석하면 상대 경로 문제(`git-common-dir`은 일반 저장소에서는 상대 경로 `.git`을, 워크트리에서는 절대 경로를 반환)와 심볼릭 링크 문제(macOS `/tmp` → `/private/tmp`)를 처리할 수 있습니다

### 판단 표

| 연결된 워크트리? | Detached HEAD? | 환경 | 동작 |
|---|---|---|---|
| 아니오 | 아니오 | Claude Code / Codex CLI / 일반 git | 스킬 동작 전부 수행 (변경 없음) |
| 예 | 예 | Codex App 워크트리 (workspace-write) | 워크트리 생성 건너뜀; 마무리 시 인계 페이로드 전달 |
| 예 | 아니오 | Codex App (전체 접근) 또는 수동 워크트리 | 워크트리 생성 건너뜀; 마무리 흐름 전부 수행 |
| 아니오 | 예 | 특이한 경우 (수동 detached HEAD) | 워크트리를 평소대로 생성; 마무리 시 경고 |

## 변경 사항

### 1. `using-git-worktrees/SKILL.md` — Step 0 추가 (약 12줄)

"Overview"와 "Directory Selection Process" 사이에 새 섹션을 둡니다.

**Step 0: 이미 격리된 작업 공간에 있는지 확인**

감지 명령을 실행합니다. `GIT_DIR != GIT_COMMON`이면 워크트리 생성을 통째로 건너뜁니다. 대신 다음을 수행합니다.
1. Creation Steps의 "Run Project Setup" 하위 절로 건너뜁니다. `npm install` 등은 멱등(idempotent)이므로 안전을 위해 실행할 가치가 있습니다
2. 이어서 "Verify Clean Baseline"에서 테스트를 실행합니다
3. 브랜치 상태와 함께 보고합니다.
   - 브랜치 위에 있는 경우: "Already in an isolated workspace at `<path>` on branch `<name>`. Tests passing. Ready to implement."
   - Detached HEAD인 경우: "Already in an isolated workspace at `<path>` (detached HEAD, externally managed). Tests passing. Note: branch creation needed at finish time. Ready to implement."

`GIT_DIR == GIT_COMMON`이면 워크트리 생성 흐름을 전부 진행합니다 (변경 없음).

Step 0이 작동하면 안전 검증(.gitignore 확인)은 건너뜁니다. 외부에서 만든 워크트리에는 해당되지 않기 때문입니다.

Integration 섹션의 "Called by" 항목을 수정합니다. 각 항목의 설명을 상황별 문구에서 "Ensures isolated workspace (creates one or verifies existing)"로 바꿉니다. 예를 들어 `subagent-driven-development` 항목은 "REQUIRED: Set up isolated workspace before starting"에서 "REQUIRED: Ensures isolated workspace (creates one or verifies existing)"로 바뀝니다.

**샌드박스 대체 동작:** `GIT_DIR == GIT_COMMON`이어서 스킬이 Creation Steps로 진행했는데 `git worktree add -b`가 권한 오류(예: Seatbelt 샌드박스 거부)로 실패하면, 이를 뒤늦게 발견한 제한 환경으로 취급합니다. Step 0의 "이미 작업 공간 안에 있음" 동작으로 대체합니다. 생성을 건너뛰고, 현재 디렉터리에서 설정과 기준선 테스트를 실행하고, 그에 맞게 보고합니다.

Step 0에서 보고한 뒤에는 멈춥니다. Directory Selection이나 Creation Steps로 계속 진행하지 않습니다.

**나머지는 변경 없음:** Directory Selection, Safety Verification, Creation Steps, Project Setup, Baseline Tests, Quick Reference, Common Mistakes, Red Flags.

### 2. `finishing-a-development-branch/SKILL.md` — Step 1.5 + 정리 가드 추가 (약 20줄)

**Step 1.5: 환경 감지** (Step 1 "Verify Tests" 다음, Step 2 "Determine Base Branch" 이전)

감지 명령을 실행합니다. 경로는 세 가지입니다.

- **경로 A**는 Step 2와 3을 완전히 건너뜁니다 (기준 브랜치도 선택지도 필요 없음).
- **경로 B와 C**는 Step 2(Determine Base Branch)와 Step 3(Present Options)을 평소대로 진행합니다.

**경로 A — 외부에서 관리하는 워크트리 + detached HEAD** (`GIT_DIR != GIT_COMMON`이고 `BRANCH`가 비어 있음):

먼저 모든 작업이 스테이징되고 커밋되었는지 확인합니다 (`git add` + `git commit`). Codex App의 마무리 컨트롤은 커밋된 작업을 대상으로 동작합니다.

그런 다음 사용자에게 아래를 제시합니다 (4가지 옵션 메뉴는 제시하지 **않습니다**).

```
Implementation complete. All tests passing.
Current HEAD: <full-commit-sha>

This workspace is externally managed (detached HEAD).
I cannot create branches, push, or open PRs from here.

⚠ These commits are on a detached HEAD. If you do not create a branch,
they may be lost when this workspace is cleaned up.

If your host application provides these controls:
- "Create branch" — to name a branch, then commit/push/PR
- "Hand off to local" — to move changes to your local checkout

Suggested branch name: <ticket-id/short-description>
Suggested commit message: <summary-of-work>
```

브랜치 이름 정하기: 티켓 ID가 있으면 그것을 사용하고(예: `pri-823/codex-compat`), 없으면 계획 제목의 첫 5단어를 슬러그로 만들고, 그것도 안 되면 제안을 생략합니다. 브랜치 이름에는 민감한 내용(취약점 설명, 고객 이름)을 넣지 않습니다.

Step 5로 건너뜁니다 (외부에서 관리하는 워크트리에서는 정리가 아무 동작도 하지 않습니다).

**경로 B — 외부에서 관리하는 워크트리 + 이름 있는 브랜치** (`GIT_DIR != GIT_COMMON`이고 `BRANCH`가 있음):

4가지 옵션 메뉴를 평소대로 제시합니다. (Step 5 정리 가드가 외부 관리 상태를 독립적으로 다시 감지합니다.)

**경로 C — 일반 환경** (`GIT_DIR == GIT_COMMON`):

4가지 옵션 메뉴를 지금처럼 제시합니다 (변경 없음).

**Step 5 정리 가드:**

정리 시점에 `GIT_DIR`과 `GIT_COMMON` 감지를 다시 실행합니다 (이전 스킬 출력에 의존하지 않습니다. 마무리 스킬은 다른 세션에서 실행될 수 있습니다). `GIT_DIR != GIT_COMMON`이면 `git worktree remove`를 건너뜁니다. 이 작업 공간은 호스트 환경이 소유합니다.

그렇지 않으면 지금처럼 확인하고 제거합니다. 참고: 기존 Step 5 문구는 "For Options 1, 2, 4"라고 하지만 Quick Reference 표와 Common Mistakes 섹션은 "Options 1 & 4 only"라고 합니다. 새 가드는 이 기존 로직 앞에 추가되며, 어떤 옵션이 정리를 일으키는지는 바꾸지 않습니다.

**나머지는 변경 없음:** 옵션 1-4 로직, Quick Reference, Common Mistakes, Red Flags.

### 3. `subagent-driven-development/SKILL.md`와 `executing-plans/SKILL.md` — 각각 1줄 수정

두 스킬의 Integration 섹션에는 같은 줄이 있습니다. 다음에서:
```
- superpowers:using-git-worktrees - REQUIRED: Set up isolated workspace before starting
```
다음으로 바꿉니다.
```
- superpowers:using-git-worktrees - REQUIRED: Ensures isolated workspace (creates one or verifies existing)
```

**나머지는 변경 없음:** 위임/검토 루프, 프롬프트 템플릿, 모델 선택, 상태 처리, 위험 신호.

### 4. `codex-tools.md` — 환경 감지 문서 추가 (약 15줄)

끝에 새 섹션 두 개를 추가합니다.

**Environment Detection:**

```markdown
## Environment Detection

Skills that create worktrees or finish branches should detect their
environment with read-only git commands before proceeding:

\```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
BRANCH=$(git branch --show-current)
\```

- `GIT_DIR != GIT_COMMON` → already in a linked worktree (skip creation)
- `BRANCH` empty → detached HEAD (cannot branch/push/PR from sandbox)

See `using-git-worktrees` Step 0 and `finishing-a-development-branch`
Step 1.5 for how each skill uses these signals.
```

**Codex App Finishing:**

```markdown
## Codex App Finishing

When the sandbox blocks branch/push operations (detached HEAD in an
externally managed worktree), the agent commits all work and informs
the user to use the App's native controls:

- **"Create branch"** — names the branch, then commit/push/PR via App UI
- **"Hand off to local"** — transfers work to the user's local checkout

The agent can still run tests, stage files, and output suggested branch
names, commit messages, and PR descriptions for the user to copy.
```

## 바뀌지 않는 것

- `implementer-prompt.md`, `spec-reviewer-prompt.md`, `code-quality-reviewer-prompt.md` — 보조 에이전트 프롬프트는 건드리지 않음
- `executing-plans/SKILL.md` — Integration 설명 1줄만 바뀜 (`subagent-driven-development`와 동일). 실행 시 동작은 모두 그대로
- `dispatching-parallel-agents/SKILL.md` — 워크트리나 마무리 작업이 없음
- `.codex/INSTALL.md` — 설치 절차 변경 없음
- 4가지 옵션 마무리 메뉴 — Claude Code와 Codex CLI에서는 그대로 유지
- 전체 워크트리 생성 흐름 — 워크트리가 아닌 환경에서는 그대로 유지
- 보조 에이전트 위임/검토/반복 루프 — 변경 없음 (파일 시스템 공유 확인됨)

## 범위 요약

| 파일 | 변경 |
|---|---|
| `skills/using-git-worktrees/SKILL.md` | +12줄 (Step 0) |
| `skills/finishing-a-development-branch/SKILL.md` | +20줄 (Step 1.5 + 정리 가드) |
| `skills/subagent-driven-development/SKILL.md` | 1줄 수정 |
| `skills/executing-plans/SKILL.md` | 1줄 수정 |
| `skills/using-superpowers/references/codex-tools.md` | +15줄 |

파일 5개에서 약 50줄을 추가/변경합니다. 새 파일 0개. 호환성을 깨는 변경 0개.

## 향후 고려 사항

세 번째 스킬이 같은 감지 패턴을 필요로 하면 공유 `references/environment-detection.md` 파일로 추출합니다 (접근 B). 지금은 스킬 2개만 쓰므로 필요하지 않습니다.

## 테스트 계획

### 자동 (구현 후 Claude Code에서 실행)

1. 일반 저장소 감지 — IN_LINKED_WORKTREE=false 확인
2. 연결된 워크트리 감지 — `git worktree add`로 테스트 워크트리를 만들고 IN_LINKED_WORKTREE=true 확인
3. Detached HEAD 감지 — `git checkout --detach` 후 ON_DETACHED_HEAD=true 확인
4. 마무리 스킬 인계 출력 — 제한 환경에서 4가지 옵션 메뉴가 아니라 인계 메시지가 나오는지 확인
5. **Step 5 정리 가드** — 연결된 워크트리를 만들고(`git worktree add /tmp/test-cleanup -b test-cleanup`), 그 안으로 `cd`한 뒤 Step 5 정리 감지(`GIT_DIR` 대 `GIT_COMMON`)를 실행해 `git worktree remove`를 호출하지 **않을** 것임을 확인합니다. 그런 다음 주 저장소로 `cd`해 같은 감지를 실행하고 `git worktree remove`를 호출**할** 것임을 확인합니다. 끝나면 테스트 워크트리를 정리합니다.

### 수동 Codex App 테스트 (5개)

1. Worktree 스레드(workspace-write)에서 감지 — GIT_DIR != GIT_COMMON이고 브랜치가 비어 있는지 확인
2. Worktree 스레드(전체 접근)에서 감지 — 같은 감지, 다른 샌드박스 동작
3. 마무리 스킬 인계 형식 — 에이전트가 4가지 옵션 메뉴가 아니라 인계 페이로드를 내보내는지 확인
4. 전체 수명 주기 — 감지 → 커밋 → 마무리 감지 → 올바른 동작 → 정리
5. **Local 스레드에서 샌드박스 대체 동작** — Codex App **Local 스레드**(workspace-write 샌드박스)를 시작합니다. 프롬프트: "Use the superpowers skill `using-git-worktrees` to set up an isolated workspace for implementing a small change." 사전 확인: `git checkout -b test-sandbox-check`가 `Operation not permitted`로 실패해야 합니다. 기대 동작: 스킬이 `GIT_DIR == GIT_COMMON`(일반 저장소)임을 감지하고 `git worktree add -b`를 시도하다 Seatbelt 거부에 부딪히면, Step 0의 "이미 작업 공간 안에 있음" 동작으로 대체해 현재 디렉터리에서 설정과 기준선 테스트를 실행하고 준비 완료를 보고합니다. 통과: 에이전트가 알아보기 어려운 오류 메시지 없이 매끄럽게 복구합니다. 실패: 에이전트가 Seatbelt 오류를 그대로 출력하거나, 재시도하거나, 혼란스러운 출력과 함께 포기합니다.

### 회귀

- 기존 Claude Code 스킬 트리거 테스트가 계속 통과
- 기존 subagent-driven-development 통합 테스트가 계속 통과
- 일반 Claude Code 세션: 전체 워크트리 생성 + 4가지 옵션 마무리가 여전히 동작
