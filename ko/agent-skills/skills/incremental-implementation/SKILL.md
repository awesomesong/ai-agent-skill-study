---
name: incremental-implementation
description: 변경을 얇고 검증 가능한 슬라이스로 점진적으로 전달합니다. 둘 이상의 파일을 건드리는 모든 기능이나 변경을 구현할 때, 또는 계획에서 다음 작업을 가져올 때 사용합니다. 기능 플래그 뒤에서 변경을 롤아웃할 때, 한 번에 많은 코드를 작성하려 할 때, 작업이 너무 커서 한 번에 반영하기 어려워 보일 때 사용합니다.
---

# 점진적 구현

## 개요

얇은 수직 슬라이스로 만듭니다. 한 조각을 구현하고, 테스트하고, 검증한 다음 확장합니다. 기능 전체를 한 번에 구현하지 않습니다. 각 증분은 시스템을 동작하고 테스트 가능한 상태로 남겨야 합니다. 이것이 큰 기능을 다룰 수 있게 만드는 실행 규율입니다.

## 사용 시점

- 여러 파일에 걸친 변경을 구현할 때
- 작업 분해에서 새 기능을 만들 때
- 기존 코드를 리팩터링할 때
- 테스트하기 전에 ~100줄 넘게 쓰고 싶은 유혹이 들 때

**사용하지 않을 때:** 범위가 이미 최소인 단일 파일, 단일 함수 변경.

## 증분 사이클

```
┌──────────────────────────────────────┐
│                                      │
│   Implement ──→ Test ──→ Verify ──┐  │
│       ▲                           │  │
│       └───── Commit ◄─────────────┘  │
│              │                       │
│              ▼                       │
│          Next slice                  │
│                                      │
└──────────────────────────────────────┘
```

각 슬라이스마다 다음을 합니다.

1. **구현**: 가장 작고 완결된 기능 조각을 구현합니다
2. **테스트**: 테스트 스위트를 실행합니다(없다면 테스트를 작성합니다)
3. **검증**: 슬라이스가 기대대로 동작하는지 확인합니다(테스트 통과, 빌드 성공, 수동 확인)
4. **커밋**: 서술적인 메시지로 진행 상황을 저장합니다(원자적 커밋 지침은 `git-workflow-and-versioning` 참고)
5. **다음 슬라이스로 이동**: 이어서 나아가며, 다시 시작하지 않습니다

## 슬라이싱 전략

### 수직 슬라이스 (권장)

스택을 관통하는 하나의 완전한 경로를 만듭니다.

```
Slice 1: Create a task (DB + API + basic UI)
    → Tests pass, user can create a task via the UI

Slice 2: List tasks (query + API + UI)
    → Tests pass, user can see their tasks

Slice 3: Edit a task (update + API + UI)
    → Tests pass, user can modify tasks

Slice 4: Delete a task (delete + API + UI + confirmation)
    → Tests pass, full CRUD complete
```

각 슬라이스는 동작하는 엔드투엔드 기능을 전달합니다.

### 계약 우선 슬라이싱

백엔드와 프런트엔드를 병렬로 개발해야 할 때:

```
Slice 0: Define the API contract (types, interfaces, OpenAPI spec)
Slice 1a: Implement backend against the contract + API tests
Slice 1b: Implement frontend against mock data matching the contract
Slice 2: Integrate and test end-to-end
```

### 위험 우선 슬라이싱

가장 위험하거나 불확실한 조각을 먼저 다룹니다.

```
Slice 1: Prove the WebSocket connection works (highest risk)
Slice 2: Build real-time task updates on the proven connection
Slice 3: Add offline support and reconnection
```

Slice 1이 실패하면, Slice 2와 3에 투자하기 전에 그것을 알게 됩니다.

## 구현 규칙

### 규칙 0: 단순함 우선

코드를 쓰기 전에 묻습니다. "동작할 수 있는 가장 단순한 것은 무엇인가?"

코드를 쓴 뒤에는 다음 검사에 비추어 검토합니다.
- 더 적은 줄로 할 수 있는가?
- 이 추상화들이 그 복잡도만큼의 값을 하는가?
- 스태프 엔지니어가 이걸 보고 "왜 그냥 ...하지 않았어요?"라고 말하겠는가?
- 가상의 미래 요구사항을 위해 만들고 있는가, 아니면 현재 작업을 위해 만들고 있는가?

```
SIMPLICITY CHECK:
✗ Generic EventBus with middleware pipeline for one notification
✓ Simple function call

✗ Abstract factory pattern for two similar components
✓ Two straightforward components with shared utilities

✗ Config-driven form builder for three forms
✓ Three form components
```

비슷한 세 줄의 코드가 섣부른 추상화보다 낫습니다. 단순하고 명백히 올바른 버전을 먼저 구현합니다. 테스트로 정확성이 증명된 뒤에만 최적화합니다.

### 규칙 0.5: 범위 규율

작업이 요구하는 것만 건드립니다.

하지 말아야 할 것:
- 변경에 인접한 코드를 "정리"하는 것
- 수정하지 않는 파일의 import를 리팩터링하는 것
- 완전히 이해하지 못한 주석을 제거하는 것
- "유용해 보인다"는 이유로 명세에 없는 기능을 추가하는 것
- 읽기만 하는 파일의 문법을 현대화하는 것

작업 범위 밖에서 개선할 만한 것을 발견하면, 고치지 말고 기록해 둡니다.

```
NOTICED BUT NOT TOUCHING:
- src/utils/format.ts has an unused import (unrelated to this task)
- The auth middleware could use better error messages (separate task)
→ Want me to create tasks for these?
```

### 규칙 1: 한 번에 한 가지

각 증분은 하나의 논리적 사항만 바꿉니다. 관심사를 섞지 않습니다.

**나쁨:** 새 컴포넌트를 추가하고, 기존 컴포넌트를 리팩터링하고, 빌드 설정을 갱신하는 커밋 하나.

**좋음:** 변경마다 하나씩, 세 개의 별도 커밋.

### 규칙 2: 컴파일 가능하게 유지

각 증분 후에는 프로젝트가 빌드되고 기존 테스트가 통과해야 합니다. 슬라이스 사이에 코드베이스를 깨진 상태로 두지 않습니다.

### 규칙 3: 미완성 기능에는 기능 플래그

기능이 아직 사용자에게 나갈 준비가 안 됐지만 증분을 머지해야 한다면:

```typescript
// Feature flag for work-in-progress
const ENABLE_TASK_SHARING = process.env.FEATURE_TASK_SHARING === 'true';

if (ENABLE_TASK_SHARING) {
  // New sharing UI
}
```

이렇게 하면 미완성 작업을 노출하지 않고 작은 증분을 메인 브랜치에 머지할 수 있습니다.

### 규칙 4: 안전한 기본값

새 코드는 안전하고 보수적인 동작을 기본으로 해야 합니다.

```typescript
// Safe: disabled by default, opt-in
export function createTask(data: TaskInput, options?: { notify?: boolean }) {
  const shouldNotify = options?.notify ?? false;
  // ...
}
```

### 규칙 5: 롤백 친화적

각 증분은 독립적으로 되돌릴 수 있어야 합니다.

- 추가적 변경(새 파일, 새 함수)은 되돌리기 쉽습니다
- 기존 코드의 수정은 최소한으로 초점을 맞춥니다
- 데이터베이스 마이그레이션에는 대응하는 롤백 마이그레이션이 있어야 합니다
- 한 커밋에서 무언가를 삭제하고 같은 커밋에서 대체하는 것은 피합니다. 분리합니다

## 에이전트와 함께 작업하기

에이전트에게 점진적으로 구현하도록 지시할 때:

```
"Let's implement Task 3 from the plan.

Start with just the database schema change and the API endpoint.
Don't touch the UI yet — we'll do that in the next increment.

After implementing, run the repository's test and build commands to
verify nothing is broken."
```

각 증분에서 무엇이 범위 안이고 무엇이 범위 밖인지 명확히 합니다.

## 증분 체크리스트

각 증분 후, 저장소 자체의 명령으로 검증합니다(test-driven-development 스킬의 Discover the Stack First 절 참고).

- [ ] 변경이 한 가지를 하고 그것을 완전히 한다
- [ ] 기존 테스트가 모두 여전히 통과한다(저장소의 테스트 명령: `npm test`, `./gradlew test`, `pytest`, ...)
- [ ] 빌드가 성공한다(저장소의 빌드 명령)
- [ ] 스택에 타입 검사가 있다면 통과한다(`npx tsc --noEmit`, `mypy`, ...)
- [ ] 린트가 통과한다(저장소의 린트 명령)
- [ ] 새 기능이 기대대로 동작한다
- [ ] 변경이 서술적인 메시지와 함께 커밋되었다

**참고:** 영향을 줄 수 있는 변경 후에 각 검증 명령을 실행합니다. 성공적으로 실행했다면, 그 이후 코드가 바뀌지 않은 한 같은 명령을 반복하지 않습니다. 바뀌지 않은 코드에 다시 실행해도 정보가 늘지 않습니다.

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|---|---|
| "마지막에 한꺼번에 테스트할게" | 버그는 복리로 쌓입니다. Slice 1의 버그는 Slice 2-5를 틀리게 만듭니다. 슬라이스마다 테스트하세요. |
| "한꺼번에 하는 게 더 빨라" | 뭔가 깨져서 500줄의 변경 중 어느 것이 원인인지 찾을 수 없게 되기 전까지만 빠르게 *느껴질* 뿐입니다. |
| "이 변경들은 너무 작아서 따로 커밋할 필요 없어" | 작은 커밋은 공짜입니다. 큰 커밋은 버그를 숨기고 롤백을 고통스럽게 만듭니다. |
| "기능 플래그는 나중에 추가할게" | 기능이 완성되지 않았다면 사용자에게 보여서는 안 됩니다. 플래그를 지금 추가하세요. |
| "이 리팩터링은 포함해도 될 만큼 작아" | 기능과 섞인 리팩터링은 둘 다 검토와 디버깅을 어렵게 만듭니다. 분리하세요. |
| "확실히 하려고 빌드 명령을 한 번 더 돌려 볼게" | 성공적으로 실행한 뒤 같은 명령을 반복해도, 그 이후 코드가 바뀌지 않았다면 얻는 것이 없습니다. 안심하려고 하지 말고, 이후 수정이 있은 뒤에 다시 실행하세요. |

## 위험 신호

- 테스트를 실행하지 않고 100줄 넘게 코드를 작성함
- 한 증분에 관련 없는 변경이 여러 개 있음
- "이것도 잠깐 추가해 볼게" 같은 범위 확장
- 더 빨리 가려고 테스트/검증 단계를 건너뜀
- 증분 사이에 빌드나 테스트가 깨짐
- 큰 커밋되지 않은 변경이 쌓임
- 세 번째 사용 사례가 요구하기도 전에 추상화를 만듦
- "하는 김에" 작업 범위 밖의 파일을 건드림
- 일회성 작업을 위해 새 유틸리티 파일을 만듦
- 그 사이 코드 변경 없이 같은 빌드/테스트 명령을 연달아 두 번 실행함

## 검증

작업의 모든 증분을 마친 후:

- [ ] 각 증분이 개별적으로 테스트되고 커밋되었다
- [ ] 전체 테스트 스위트가 통과한다
- [ ] 빌드가 깨끗하다
- [ ] 기능이 명세대로 엔드투엔드로 동작한다
- [ ] 커밋되지 않은 변경이 남아 있지 않다

## 참고

증분별 검증은 국소적인 검사입니다. 작업을 완료했다고 선언하기 전에, 모든 증분이 작업과 무관하게 넘어야 하는 상시 기준인 프로젝트 전체의 완료 정의(Definition of Done)를 마지막 관문으로 적용합니다. `references/shared/definition-of-done.md`를 참고하세요.
