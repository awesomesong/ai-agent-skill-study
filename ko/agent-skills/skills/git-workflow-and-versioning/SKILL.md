---
name: git-workflow-and-versioning
description: "git 워크플로 관행을 체계화합니다. 모든 코드 변경 시 사용합니다. 커밋, 브랜치 작업, 충돌 해결, 어지러운 작업 트리의 커밋되지 않은 작업을 깔끔한 원자적 커밋으로 나누기, 풀 리퀘스트(PR) 열기 또는 검토, 원격 저장소로 푸시할 때, 또는 여러 병렬 작업 흐름에 걸쳐 작업을 정리해야 할 때 사용합니다. 릴리스를 만들거나, 시맨틱 버전 증가를 정하거나, 태그를 달거나, 변경 로그를 작성할 때 사용합니다. 커밋 메시지나 변경 로그 항목을 써 달라는 요청, 또는 변경을 커밋으로 나눠 달라는 요청을 받았을 때는, diff가 인라인으로 붙어 있어 메시지를 쉽게 쓸 수 있어 보이더라도 사용합니다."
---

# Git 워크플로와 버전 관리

## 개요

git은 안전망입니다. 커밋은 저장 지점, 브랜치는 샌드박스, 이력은 문서로 취급하십시오. AI 에이전트가 코드를 빠르게 생성하는 환경에서, 규율 있는 버전 관리는 변경을 관리 가능하고, 검토 가능하며, 되돌릴 수 있게 유지하는 장치입니다.

## 사용 시점

항상 사용합니다. 모든 코드 변경은 git을 거칩니다.

## 핵심 원칙

### 트렁크 기반 개발 (권장)

`main`을 항상 배포 가능한 상태로 유지합니다. 1~3일 안에 다시 병합되는 수명이 짧은 기능 브랜치에서 작업합니다. 수명이 긴 개발 브랜치는 숨은 비용입니다. 갈라지고, 병합 충돌을 만들고, 통합을 지연시킵니다. DORA 연구는 트렁크 기반 개발이 고성과 엔지니어링 팀과 일관되게 상관관계가 있음을 보여 줍니다.

```
main ──●──●──●──●──●──●──●──●──●──  (항상 배포 가능)
        ╲      ╱  ╲    ╱
         ●──●─╱    ●──╱    ← 수명이 짧은 기능 브랜치 (1-3일)
```

이것이 권장 기본값입니다. gitflow나 수명이 긴 브랜치를 쓰는 팀도 원칙(원자적 커밋, 작은 변경, 설명적인 메시지)을 자신들의 브랜치 모델에 맞게 적용할 수 있습니다. 특정 브랜치 전략보다 커밋 규율이 더 중요합니다.

- **개발 브랜치는 비용입니다.** 브랜치가 하루 살아 있을 때마다 병합 위험이 쌓입니다.
- **릴리스 브랜치는 허용됩니다.** main이 앞으로 나아가는 동안 릴리스를 안정화해야 할 때입니다.
- **기능 플래그 > 긴 브랜치.** 미완성 작업은 몇 주씩 브랜치에 두기보다 플래그 뒤에 숨겨 배포하는 편이 낫습니다.

### 1. 일찍, 자주 커밋하기

성공한 증분마다 자체 커밋을 만듭니다. 커밋되지 않은 큰 변경을 쌓아 두지 마십시오.

```
작업 패턴:
  슬라이스 구현 → 테스트 → 검증 → 커밋 → 다음 슬라이스

이렇게 하지 않습니다:
  전부 구현 → 동작하길 기도 → 거대한 커밋
```

커밋은 저장 지점입니다. 다음 변경이 무언가를 망가뜨리면 마지막으로 정상이던 상태로 즉시 되돌릴 수 있습니다.

### 2. 원자적 커밋

각 커밋은 하나의 논리적 일만 합니다.

```
# 좋음: 각 커밋이 자기완결적
git log --oneline
a1b2c3d Add task creation endpoint with validation
d4e5f6g Add task creation form component
h7i8j9k Connect form to API and add loading state
m1n2o3p Add task creation tests (unit + integration)

# 나쁨: 모든 것이 뒤섞임
git log --oneline
x1y2z3a Add task feature, fix sidebar, update deps, refactor utils
```

### 3. 설명적인 메시지

커밋 메시지는 무엇(what)만이 아니라 왜(why)를 설명합니다.

```
# 좋음: 의도를 설명
feat: add email validation to registration endpoint

Prevents invalid email formats from reaching the database.
Uses Zod schema validation at the route handler level,
consistent with existing validation patterns in auth.ts.

# 나쁨: diff만 봐도 뻔한 내용을 서술
update auth.ts
```

**형식:**
```
<type>: <short description>

<optional body explaining why, not what>
```

**타입:**
- `feat` — 새 기능
- `fix` — 버그 수정
- `refactor` — 버그를 고치거나 기능을 추가하지 않는 코드 변경
- `test` — 테스트 추가 또는 수정
- `docs` — 문서만 변경
- `chore` — 도구, 의존성, 설정

### 4. 관심사 분리하기

서식 변경과 동작 변경을 합치지 마십시오. 리팩터링과 기능을 합치지 마십시오. 변경 종류마다 별도 커밋으로 하고, 가능하면 별도 PR로 합니다.

```
# 좋음: 관심사 분리
git commit -m "refactor: extract validation logic to shared utility"
git commit -m "feat: add phone number validation to registration"

# 나쁨: 관심사 혼합
git commit -m "refactor validation and add phone number field"
```

**리팩터링과 기능 작업을 분리하십시오.** 리팩터링 변경과 기능 변경은 서로 다른 두 변경이므로 따로 제출합니다. 그러면 각 변경을 검토하고, 되돌리고, 이력에서 이해하기가 쉬워집니다. 작은 정리(변수 이름 바꾸기 등)는 검토자의 재량에 따라 기능 커밋에 포함할 수 있습니다.

### 5. 변경 크기 맞추기

커밋/PR당 약 100줄을 목표로 합니다. 약 1000줄을 넘는 변경은 나눠야 합니다. 큰 변경을 쪼개는 방법은 `code-review-and-quality`의 분할 전략을 참고하십시오.

```
~100줄  → 검토하기 쉽고, 되돌리기 쉬움
~300줄  → 하나의 논리적 변경으로는 허용 가능
~1000줄 → 더 작은 변경으로 분할
```

## 브랜치 전략

### 기능 브랜치

```
main (항상 배포 가능)
  │
  ├── feature/task-creation    ← 브랜치당 기능 하나
  ├── feature/user-settings    ← 병렬 작업
  └── fix/duplicate-tasks      ← 버그 수정
```

- `main`(또는 팀의 기본 브랜치)에서 브랜치를 땁니다
- 브랜치 수명을 짧게 유지합니다(1~3일 안에 병합). 수명이 긴 브랜치는 숨은 비용입니다
- 병합 후에는 브랜치를 삭제합니다
- 미완성 기능은 수명이 긴 브랜치보다 기능 플래그를 선호합니다

### 브랜치 이름

```
feature/<short-description>   → feature/task-creation
fix/<short-description>       → fix/duplicate-tasks
chore/<short-description>     → chore/update-deps
refactor/<short-description>  → refactor/auth-module
```

## 워크트리 활용

병렬 AI 에이전트 작업에는 git 워크트리를 사용해 여러 브랜치를 동시에 운용합니다.

```bash
# 새 기능 브랜치에 워크트리 생성
git worktree add -b feature/task-creation ../project-feature-a
git worktree add -b feature/user-settings ../project-feature-b

# 기존 브랜치라면 경로를 먼저 지정합니다:
# git worktree add ../project-feature-a feature/task-creation

# 각 워크트리는 자기 브랜치를 가진 별도의 디렉터리입니다
# 에이전트들이 서로 간섭하지 않고 병렬로 작업할 수 있습니다
ls ../
  project/              ← main 브랜치
  project-feature-a/    ← task-creation 브랜치
  project-feature-b/    ← user-settings 브랜치

# 끝나면 병합하고 정리합니다
git worktree remove ../project-feature-a
```

장점:
- 여러 에이전트가 서로 다른 기능을 동시에 작업할 수 있습니다
- 브랜치 전환이 필요 없습니다(각 디렉터리가 자기 브랜치를 가집니다)
- 한 실험이 실패하면 워크트리를 삭제하면 됩니다. 잃는 것이 없습니다
- 명시적으로 병합하기 전까지 변경이 격리됩니다

## 저장 지점 패턴

```
에이전트가 작업 시작
    │
    ├── 변경을 하나 만듦
    │   ├── 테스트 통과? → 커밋 → 계속
    │   └── 테스트 실패? → 마지막 커밋으로 되돌림 → 조사
    │
    ├── 또 다른 변경을 만듦
    │   ├── 테스트 통과? → 커밋 → 계속
    │   └── 테스트 실패? → 마지막 커밋으로 되돌림 → 조사
    │
    └── 기능 완성 → 모든 커밋이 깔끔한 이력을 이룸
```

이 패턴 덕분에 한 증분 이상의 작업을 잃는 일이 없습니다. 에이전트가 궤도를 이탈해도 `git reset --hard HEAD`로 마지막으로 성공한 상태로 돌아갈 수 있습니다.

## 변경 요약

어떤 수정이든 끝난 뒤에는 구조화된 요약을 제공합니다. 그러면 검토가 쉬워지고, 범위 규율이 문서화되며, 의도치 않은 변경이 드러납니다.

```
CHANGES MADE:
- src/routes/tasks.ts: Added validation middleware to POST endpoint
- src/lib/validation.ts: Added TaskCreateSchema using Zod

THINGS I DIDN'T TOUCH (intentionally):
- src/routes/auth.ts: Has similar validation gap but out of scope
- src/middleware/error.ts: Error format could be improved (separate task)

POTENTIAL CONCERNS:
- The Zod schema is strict — rejects extra fields. Confirm this is desired.
- Added zod as a dependency (72KB gzipped) — already in package.json
```

이 패턴은 잘못된 가정을 일찍 잡아내고 검토자에게 변경의 명확한 지도를 줍니다. 특히 "DIDN'T TOUCH" 섹션이 중요합니다. 범위 규율을 지켰고 요청하지 않은 대대적 개조에 나서지 않았음을 보여 주기 때문입니다.

## 커밋 전 위생 점검

기계가 소비하는 status, diff, 이력 출력에는 `references/shared/agent-first-clis.md`의 안정적인 Git 형식과 안전 경계를 사용합니다.

모든 커밋 전에:

```bash
# 1. 커밋하려는 내용을 확인
git diff --staged

# 2. 비밀 정보가 없는지 확인 (일치하는 파일 이름만 나열 — 출력이 있으면 검토)
git diff --staged -i -G'password|secret|api_key|token' --name-only

# 3. 테스트 실행
npm test

# 4. 린트 실행
npm run lint

# 5. 타입 검사 실행
npx tsc --noEmit
```

git 훅으로 자동화합니다.

```json
// package.json (lint-staged + husky 사용)
{
  "lint-staged": {
    "*.{ts,tsx}": ["eslint --fix", "prettier --write"],
    "*.{json,md}": ["prettier --write"]
  }
}
```

## 생성된 파일 다루기

- **생성된 파일은** 프로젝트가 기대하는 경우에만 커밋합니다(예: `package-lock.json`, Prisma 마이그레이션)
- **커밋하지 않을 것**: 빌드 산출물(`dist/`, `.next/`), 환경 파일(`.env`), IDE 설정(공유 목적이 아닌 `.vscode/settings.json`)
- **`.gitignore`를 두고** 다음을 포함합니다: `node_modules/`, `dist/`, `.env`, `.env.local`, `*.pem`

## 디버깅에 git 활용하기

```bash
# 버그를 도입한 커밋 찾기
git bisect start
git bisect bad HEAD
git bisect good <known-good-commit>
# git이 중간 지점을 체크아웃합니다. 각 지점에서 테스트를 실행해 범위를 좁힙니다

# 최근 변경 내용 보기
git log --oneline -20
git diff HEAD~5..HEAD -- src/

# 특정 줄을 마지막으로 바꾼 사람 찾기
git blame src/services/task.ts

# 커밋 메시지에서 키워드 검색
git log --grep="validation" --oneline
```

## 릴리스와 버전 관리

커밋은 *여러분*이 변경을 추적하는 방식이고, **버전**은 *소비자*가 변경을 추적하는 방식입니다. 다른 팀, 배포된 패키지, 배포된 클라이언트 등 무언가가 여러분의 코드에 의존하는 순간부터, "main의 최신본"은 "내가 지금 무엇을 실행 중이고 업그레이드해도 안전한가?"라는 질문에 대한 충분한 답이 아니게 됩니다. 버전 번호와 변경 로그가 그 질문에 답하는 계약입니다.

### 시맨틱 버저닝

소비자가 있는 모든 것은 `MAJOR.MINOR.PATCH`로 버전을 매기고, 숫자가 의미를 담도록 합니다.

```
  MAJOR  호환성을 깨는 변경 — 업그레이드하려면 소비자가 코드를 바꿔야 함
  MINOR  새 기능, 하위 호환 — 업그레이드해도 안전
  PATCH  버그 수정, 하위 호환 — 업그레이드해도 안전
```

숫자는 약속이므로 코드가 그 약속과 일치하도록 만드십시오. 소비자가 의존하던 동작을 바꾸는 "패치"는 위장한 메이저 변경입니다(하이럼의 법칙, `api-and-interface-design` 스킬 참고). 변경이 호환성을 깨는지 불확실하면 깨는 것으로 간주하십시오. 예상치 못한 메이저 버전이 소비자가 망가지는 것보다 훨씬 저렴합니다.

### 릴리스에 태그를 달고, 태그를 진실의 원천으로 삼기

릴리스는 움직이는 브랜치가 아니라 이력의 불변 지점입니다. 언제든 재현할 수 있도록 태그를 답니다.

```bash
git tag -a v1.4.0 -m "Release 1.4.0"
git push origin v1.4.0
```

버전은 여기저기 흩어진 파일에서 손으로 고치지 말고 태그에서 도출하십시오. 그러면 산출물, 태그, 변경 로그가 서로 어긋날 수 없습니다.

### 사람을 위한 변경 로그 유지하기

변경 로그는 `git log`가 아닙니다. "무엇이 바뀌었고 내게 중요한가?"에 대한, 소비자를 위해 선별한 답입니다. `Added / Changed / Fixed / Deprecated / Removed / Security`로 묶고, 최신 항목을 위에 두며, 모든 항목을 내부 메커니즘이 아니라 사용자에게 미치는 영향 중심으로 표현합니다.

```markdown
## [1.4.0] - 2025-06-12
### Added
- Bulk task import via CSV
### Fixed
- Timezone drift in recurring task due dates
### Deprecated
- `GET /v1/tasks/all` — use the paginated `GET /v1/tasks` (removal in 2.0)
```

항목은 영향이 생생할 때, 즉 변경을 만드는 바로 그 변경 안에서 작성하십시오. 릴리스 시점에 커밋 고고학으로 재구성하지 마십시오. 호환성을 깨는 변경에는 마이그레이션 안내와 폐기 유예 기간을 둡니다(`deprecation-and-migration` 스킬을 따르십시오). 실제 릴리스 출시는 `shipping-and-launch` 스킬의 일이며, 이 섹션은 그것에 입력을 제공하는 버전 관리 계약입니다.

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|---|---|
| "기능이 끝나면 커밋하겠다" | 거대한 커밋 하나는 검토, 디버깅, 되돌리기가 불가능합니다. 슬라이스마다 커밋하십시오. |
| "메시지는 중요하지 않다" | 메시지는 문서입니다. 미래의 여러분(그리고 미래의 에이전트)이 무엇이 왜 바뀌었는지 이해해야 합니다. |
| "나중에 전부 squash하면 된다" | squash는 개발의 서사를 파괴합니다. 처음부터 깔끔한 증분 커밋을 선호하십시오. |
| "브랜치는 부담이다" | 수명이 짧은 브랜치는 비용이 없고 충돌하는 작업이 부딪히는 것을 막아 줍니다. 문제는 수명이 긴 브랜치입니다. 1~3일 안에 병합하십시오. |
| "이 변경은 나중에 나누겠다" | 큰 변경은 검토하기 어렵고, 배포 위험이 크며, 되돌리기도 어렵습니다. 제출한 뒤가 아니라 제출하기 전에 나누십시오. |
| "`.gitignore`는 필요 없다" | 운영 비밀이 담긴 `.env`가 커밋되기 전까지만 그렇습니다. 즉시 설정하십시오. |
| "작은 수정일 뿐이니 패치만 올리면 된다" | 소비자가 관찰할 수 있는 것을 확인하십시오. 그들이 의존하던 동작의 변경은 diff 크기와 무관하게 메이저입니다. |
| "변경 로그는 그냥 커밋 로그다" | 커밋은 여러분을 위한 것이고, 변경 로그는 영향에 따라 선별된 소비자를 위한 것입니다. 원시 커밋에서 생성하면 중요한 내용이 묻힙니다. |
| "변경 로그는 릴리스 때 쓰겠다" | 그때쯤이면 영향은 기억에 의존해 재구성되고 절반은 빠져 있습니다. 변경과 함께 항목을 쓰십시오. |

## 위험 신호(Red Flags)

- 커밋되지 않은 큰 변경이 쌓임
- "fix", "update", "misc" 같은 커밋 메시지
- 서식 변경이 동작 변경과 섞임
- 프로젝트에 `.gitignore`가 없음
- `node_modules/`, `.env`, 빌드 산출물을 커밋함
- main에서 크게 갈라진 수명 긴 브랜치
- 공유 브랜치에 강제 푸시(force-push)
- 호환성을 깨는 변경이 마이너 또는 패치 버전 증가로 배포됨
- 태그가 없는 릴리스, 또는 태그와 어긋나게 손으로 고친 버전 번호
- 사용자에게 영향을 주는 릴리스인데 변경 로그 항목이 없거나, 커밋 메시지를 그대로 쏟아 놓은 변경 로그

## 검증

모든 커밋에 대해:

- [ ] 커밋이 하나의 논리적 일만 한다
- [ ] 메시지가 이유를 설명하고 타입 규칙을 따른다
- [ ] 커밋 전에 테스트가 통과한다
- [ ] diff에 비밀 정보가 없다
- [ ] 서식만 바꾼 변경이 동작 변경과 섞여 있지 않다
- [ ] `.gitignore`가 표준 제외 대상을 포함한다

모든 릴리스(소비자가 있는 모든 것)에 대해:

- [ ] 버전 증가가 변경에 부합한다: 호환성 파괴 → major, 추가 → minor, 수정 → patch
- [ ] 릴리스에 태그가 달려 있고, 버전은 태그에서 도출되며 손으로 고쳐 어긋나 있지 않다
- [ ] 변경 로그에 이 버전에 대해 영향별로 묶은, 사람이 읽을 수 있는 선별된 항목이 있다
