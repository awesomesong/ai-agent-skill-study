---
name: finishing-a-development-branch
description: 구현이 끝나고 모든 테스트가 통과했으며, 작업을 어떻게 통합할지 결정해야 할 때 사용합니다
---

# 개발 브랜치 마무리하기

## 개요

**핵심 원칙:** 테스트 검증 → 환경 감지 → 선택지 제시 → 선택 실행 → 정리.

**시작할 때 알립니다:** "finishing-a-development-branch 스킬을 사용해 이 작업을 마무리하겠습니다."

## 1단계: 테스트 검증

프로젝트의 전체 테스트 스위트(`npm test` / `cargo test` / `pytest` / `go test ./...`)를 실행합니다.

**테스트가 실패하면** 실패를 보고하고 멈춥니다. 선택지 메뉴는 스위트가 초록불이 된 뒤에 나옵니다.

```
Tests failing (<N> failures). Must fix before completing:

[Show failures]
```

**테스트가 통과하면:** 2단계로 계속합니다.

## 2단계: 환경 감지

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
# 작업 공간 안에 있는 지금 값을 캡처한다 — 5단계에서 디렉터리를 바꾸고 나서
# 정리(6단계)가 이 값을 필요로 한다
WORKTREE_PATH=$(git rev-parse --show-toplevel)
```

이 값으로 어떤 메뉴를 보여 줄지와 정리 방식이 정해집니다.

| 상태 | 메뉴 | 정리 |
|-------|------|---------|
| `GIT_DIR == GIT_COMMON` (일반 저장소) | 표준 3가지 선택지 | 정리할 워크트리 없음 |
| `GIT_DIR != GIT_COMMON`, 이름 있는 브랜치 | 표준 3가지 선택지 | 출처(provenance) 기반 (6단계 참조) |
| `GIT_DIR != GIT_COMMON`, detached HEAD | 축소된 2가지 선택지 (머지 없음) | 외부에서 관리됨 — 그대로 둠 |

## 3단계: 기준 브랜치 결정

기준 브랜치는 이 작업이 갈라져 나온 브랜치입니다. 보통 계획, 대화, 또는 브랜치의 업스트림에 이름이 나와 있습니다. 아직 알 수 없다면 이렇게 묻습니다: "이 브랜치는 <가장 유력한 추측>에서 갈라졌는데, 맞습니까?" 머지하기 전에 확인합니다. 잘못된 기준에 머지하면 되돌리기 비쌉니다.

## 4단계: 선택지 제시

**일반 저장소와 이름 있는 브랜치의 워크트리 — 정확히 이 3가지 선택지를 제시합니다.**

```
Implementation complete. What would you like to do?

1. Merge back to <base-branch> locally
2. Push and create a Pull Request
3. Keep the branch as-is (I'll handle it later)

Which option?
```

**Detached HEAD — 정확히 이 2가지 선택지를 제시합니다.**

```
Implementation complete. You're on a detached HEAD (externally managed workspace).

1. Push as new branch and create a Pull Request
2. Keep as-is (I'll handle it later)

Which option?
```

메뉴는 쓰인 그대로 제시합니다. 간결하게, 위 목록에 있는 선택지만 넣습니다. 작업을 폐기하는 것은 사람 파트너가 명시적으로 요청할 때만 일어납니다(아래의 "사람 파트너가 작업 폐기를 요청하는 경우" 참조). 그들의 답을 기다립니다. 통합 결정은 그들의 몫입니다.

## 5단계: 선택 실행

### 선택지 1: 로컬에서 머지

```bash
# CWD 안전을 위해 메인 저장소 루트를 구한다
MAIN_ROOT=$(git -C "$(git rev-parse --git-common-dir)/.." rev-parse --show-toplevel)
cd "$MAIN_ROOT"

# 먼저 머지한다 — 무엇이든 제거하기 전에 성공을 확인한다
git checkout <base-branch>
git pull
git merge <feature-branch>

# 머지된 결과에서 테스트를 검증한다
<test command>
```

머지된 결과에서 테스트가 실패하면: 멈추고, 워크트리와 브랜치를 그대로 두고, 원인을 조사합니다. 아무것도 푸시되지 않았으므로 머지는 로컬에 있고 복구할 수 있습니다.

머지된 결과가 초록불이 되면: 워크트리를 정리하고(6단계), 그다음 브랜치를 삭제합니다.

```bash
git branch -d <feature-branch>
```

### 선택지 2: 푸시하고 PR 생성

```bash
git push -u origin <feature-branch>
# detached HEAD에서는 원격에 새 브랜치 이름을 지정한다:
# git push origin HEAD:refs/heads/<new-branch>
```

그런 다음 포지(forge)의 도구로 <base-branch>를 대상으로 풀/머지 리퀘스트를 만듭니다. CLI가 있으면 CLI를 쓰고, 없으면 대부분의 포지가 푸시할 때 출력하는 생성 URL을 씁니다. 저장소에 PR 템플릿과 관례가 있으면 따르고, URL을 사람 파트너에게 보고합니다.

워크트리는 유지합니다. 사람 파트너가 PR 피드백을 거기서 반영합니다.

### 선택지 3: 그대로 유지

보고합니다: "브랜치 <name>을 유지합니다. 워크트리는 <path>에 보존되어 있습니다."

### 사람 파트너가 작업 폐기를 요청하는 경우

이 경로는 작업을 버리라는 명시적 요청에 대한 응답으로서만 존재합니다. 먼저 확인합니다.

```
This will permanently delete:
- Branch <name>
- All commits: <commit-list>
- Worktree at <path>

Type 'discard' to confirm.
```

정확히 그 확인을 기다립니다. 확인이 오면:

```bash
MAIN_ROOT=$(git -C "$(git rev-parse --git-common-dir)/.." rev-parse --show-toplevel)
cd "$MAIN_ROOT"
```

그런 다음 워크트리를 정리하고(6단계) 브랜치를 강제 삭제합니다.

```bash
git branch -D <feature-branch>
```

## 6단계: 작업 공간 정리

**선택지 1과 확인된 폐기에서 실행됩니다.** 선택지 2와 3은 항상 워크트리를 보존합니다. 두 경우 모두 호출자가 이미 메인 저장소 루트로 디렉터리를 옮겼으며(워크트리 제거는 워크트리 밖에서 실행해야 합니다), 디렉터리를 옮기기 전인 2단계에서 캡처한 `GIT_DIR`/`GIT_COMMON`/`WORKTREE_PATH` 값을 사용합니다.

**`GIT_DIR == GIT_COMMON`이면:** 일반 저장소이므로 정리할 워크트리가 없습니다. 끝입니다.

**`WORKTREE_PATH`가 `.worktrees/` 또는 `worktrees/` 아래에 있으면:** Superpowers가 이 워크트리를 만들었으므로 정리는 우리 몫입니다.

```bash
git worktree remove "$WORKTREE_PATH"
git worktree prune  # 자가 치유: 낡은 등록 정보를 정리한다
```

**제거가 거부되면** (`contains modified or untracked files`): 워크트리에 다른 어디에도 없는 파일, 즉 커밋하지 않은 계획, 메모, 임시 작업물이 들어 있는 것입니다. 스스로의 판단으로 `--force`를 쓰지 마십시오. 무엇이 걸려 있는지 사람 파트너에게 보여 주고 묻습니다.

```bash
git -C "$WORKTREE_PATH" status --porcelain -uall
```

```
Worktree removal refused — these files were never committed:

<file list>

1. Commit them to <branch> before cleanup
2. Move them into <main repo root>
3. Delete them (unrecoverable)

Which?
```

선택을 수행한 다음 워크트리를 제거합니다.

**그 외의 경우:** 호스트 환경이 이 작업 공간을 소유하므로 그대로 둡니다. 플랫폼이 작업 공간 종료 도구를 제공한다면 그것을 사용합니다.

## 빠른 참조

| 선택지 | 머지 | 푸시 | 워크트리 유지 | 브랜치 정리 |
|--------|-------|------|---------------|----------------|
| 1. 로컬 머지 | 예 | - | - | 예 |
| 2. PR 생성 | - | 예 | 예 | - |
| 3. 그대로 유지 | - | - | 예 | - |
| 폐기 (명시적 요청 시에만) | - | - | - | 예 (강제) |

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|--------|---------|
| "이 세션 초반에 테스트가 통과했다" | 통합하려는 바로 그 트리에서 스위트를 실행하십시오. 초록불은 그것이 실행된 트리에 대해서만 증명합니다. |
| "당연히 머지하길 원할 것이다" | 통합은 사람 파트너의 결정입니다. 메뉴를 제시하고 기다리십시오. |
| "이 기능은 끝난 것 같으니 폐기를 제안하겠다" | 메뉴는 쓰인 그대로 완결되어 있습니다. 폐기는 사람 파트너가 분명한 말로 요청할 때만 일어납니다. |
| "'응, 없애 버려'는 확인으로 친다" | 입력된 단어 `discard`만이 삭제를 승인합니다. |
| "PR이 올라갔으니 이제 워크트리는 짐이다" | PR 피드백은 그 워크트리에서 반영합니다. 작업이 반영될 때까지 남겨 둡니다. |
| "이 다른 워크트리도 낡아 보이니 같이 정리하겠다" | `.worktrees/` 또는 `worktrees/` 아래의 워크트리만 정리합니다. 그 밖의 모든 것은 호스트의 것입니다. |
| "제거가 거부됐지만 `--force`는 정리를 마무리하는 것일 뿐이다" | 거부는 그 워크트리에만 있는 파일이 있다는 뜻입니다. `--force`는 그것을 영구히 파괴합니다. 사람 파트너에게 보여 주고 물으십시오. |
| "머지된 결과의 실패는 아마 불안정한(flaky) 테스트일 것이다" | 머지된 결과가 실패하면 모든 것이 멈춥니다. 조사하는 동안 브랜치와 워크트리는 그대로 둡니다. |
| "기준 브랜치는 당연히 main이다" | 분기점을 확인하거나 물으십시오. 잘못된 기준에 머지하면 되돌리기 비쌉니다. |
| "푸시가 거부됐으니 force-push로 해결하겠다" | 푸시 거부는 원격이 움직였다는 뜻입니다. 조사하십시오. force-push는 사람 파트너가 명시적으로 요청할 때만 합니다. |
