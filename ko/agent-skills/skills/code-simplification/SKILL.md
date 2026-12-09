---
name: code-simplification
description: 명료성을 위해 코드를 단순화합니다. 동작을 바꾸지 않고 명료성을 위해 코드를 리팩터링할 때 사용합니다. 코드가 동작은 하지만 읽고, 유지보수하고, 확장하기가 필요 이상으로 어려울 때 사용합니다. 불필요한 복잡성이 쌓인 코드를 검토할 때 사용합니다. 이미 동작하는 함수나 모듈을 단순화하거나, 정리하거나, 중첩을 줄여 달라는 요청을 받았을 때 사용합니다. 코드가 인라인으로 붙여 넣어졌고 그 밖에 바꿀 것이 없는 경우에도 마찬가지입니다.
---

# 코드 단순화

> [Claude Code Simplifier 플러그인](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-simplifier/agents/code-simplifier.md)에서 영감을 받았습니다. 여기서는 모든 AI 코딩 에이전트에 쓸 수 있는, 모델에 구애받지 않는 프로세스 중심 스킬로 각색했습니다.

## 개요

정확한 동작을 보존하면서 복잡성을 줄여 코드를 단순화합니다. 목표는 줄 수를 줄이는 것이 아니라, 읽고, 이해하고, 수정하고, 디버깅하기 더 쉬운 코드를 만드는 것입니다. 모든 단순화는 간단한 테스트를 통과해야 합니다. "새로 합류한 팀원이 원래 코드보다 이것을 더 빨리 이해할까?"

## 사용 시점

- 기능이 동작하고 테스트도 통과하지만, 구현이 필요 이상으로 무겁게 느껴질 때
- 코드 검토에서 가독성이나 복잡성 문제가 지적되었을 때
- 깊이 중첩된 로직, 긴 함수, 불분명한 이름을 마주쳤을 때
- 시간에 쫓겨 작성한 코드를 리팩터링할 때
- 여러 파일에 흩어진 관련 로직을 통합할 때
- 중복이나 불일치를 들여온 변경을 병합한 뒤

**사용하지 말아야 할 때:**

- 코드가 이미 깔끔하고 읽기 쉬울 때 - 단순화를 위한 단순화는 하지 않습니다
- 코드가 무엇을 하는지 아직 이해하지 못했을 때 - 단순화하기 전에 먼저 이해합니다
- 성능이 핵심인 코드이고 "더 단순한" 버전이 측정 가능할 만큼 느릴 때
- 모듈 전체를 다시 쓰려는 참일 때 - 버릴 코드를 단순화하는 것은 노력 낭비입니다

## 다섯 가지 원칙

### 1. 동작을 정확히 보존한다

코드가 무엇을 하는지가 아니라, 그것을 어떻게 표현하는지만 바꿉니다. 모든 입력, 출력, 부수 효과, 오류 동작, 엣지 케이스가 동일하게 유지되어야 합니다. 어떤 단순화가 동작을 보존하는지 확신할 수 없다면 하지 마십시오.

```
모든 변경 전에 물어볼 것:
→ 모든 입력에 대해 같은 출력을 내는가?
→ 같은 오류 동작을 유지하는가?
→ 같은 부수 효과와 순서를 보존하는가?
→ 기존 테스트가 수정 없이 모두 통과하는가?
```

### 2. 프로젝트 관례를 따른다

단순화란 코드베이스와 더 일관되게 만드는 것이지, 외부의 취향을 강요하는 것이 아닙니다. 단순화하기 전에:

```
1. CLAUDE.md / 프로젝트 관례를 읽는다
2. 이웃한 코드가 비슷한 패턴을 어떻게 다루는지 살핀다
3. 다음 항목에서 프로젝트의 스타일에 맞춘다:
   - import 순서와 모듈 시스템
   - 함수 선언 스타일
   - 명명 규칙
   - 오류 처리 패턴
   - 타입 어노테이션의 깊이
```

프로젝트의 일관성을 깨는 단순화는 단순화가 아니라 불필요한 소란(churn)입니다.

### 3. 영리함보다 명료함을 택한다

압축된 버전을 해석하는 데 잠깐의 정신적 멈춤이 필요하다면, 명시적인 코드가 압축된 코드보다 낫습니다.

```typescript
// 불명확: 빽빽한 삼항 연산자 체인
const label = isNew ? 'New' : isUpdated ? 'Updated' : isArchived ? 'Archived' : 'Active';

// 명확: 읽기 쉬운 매핑
function getStatusLabel(item: Item): string {
  if (item.isNew) return 'New';
  if (item.isUpdated) return 'Updated';
  if (item.isArchived) return 'Archived';
  return 'Active';
}
```

```typescript
// 불명확: 인라인 로직이 들어간 reduce 체인
const result = items.reduce((acc, item) => ({
  ...acc,
  [item.id]: { ...acc[item.id], count: (acc[item.id]?.count ?? 0) + 1 }
}), {});

// 명확: 이름 붙은 중간 단계
const countById = new Map<string, number>();
for (const item of items) {
  countById.set(item.id, (countById.get(item.id) ?? 0) + 1);
}
```

### 4. 균형을 유지한다

단순화에는 과도한 단순화라는 실패 양상이 있습니다. 다음 함정을 조심하십시오.

- **지나치게 공격적인 인라이닝** - 개념에 이름을 붙여 주던 헬퍼를 없애면 호출 지점이 더 읽기 어려워집니다
- **무관한 로직의 결합** - 단순한 함수 둘을 하나의 복잡한 함수로 합치는 것은 더 단순한 것이 아닙니다
- **"불필요한" 추상화 제거** - 어떤 추상화는 복잡성이 아니라 확장성이나 테스트 용이성을 위해 존재합니다
- **줄 수 최적화** - 목표는 줄 수가 적은 것이 아니라 이해하기 쉬운 것입니다

### 5. 변경된 부분으로 범위를 한정한다

기본적으로 최근에 수정된 코드를 단순화합니다. 명시적으로 범위를 넓히라는 요청이 없는 한, 무관한 코드를 지나가다 리팩터링하지 마십시오. 범위 없는 단순화는 diff에 잡음을 만들고 의도치 않은 회귀(regression)의 위험을 키웁니다.

## 단순화 과정

### 1단계: 손대기 전에 이해한다 (체스터턴의 울타리)

무엇이든 바꾸거나 없애기 전에, 그것이 왜 존재하는지 이해합니다. 이것이 체스터턴의 울타리(Chesterton's Fence)입니다. 길을 가로지르는 울타리가 왜 있는지 모르겠다면 그것을 허물지 마십시오. 먼저 이유를 이해하고, 그 이유가 여전히 유효한지 판단합니다.

```
단순화하기 전에 답할 것:
- 이 코드의 책임은 무엇인가?
- 무엇이 이것을 호출하는가? 이것은 무엇을 호출하는가?
- 엣지 케이스와 오류 경로는 무엇인가?
- 기대 동작을 정의하는 테스트가 있는가?
- 왜 이렇게 작성되었을까? (성능? 플랫폼 제약? 역사적 이유?)
- git blame을 확인한다: 이 코드의 원래 맥락은 무엇이었는가?
```

이에 답할 수 없다면 아직 단순화할 준비가 되지 않은 것입니다. 먼저 맥락을 더 읽으십시오.

### 2단계: 단순화 기회를 식별한다

다음 패턴을 훑어보십시오. 각각 막연한 냄새가 아니라 구체적인 신호입니다.

**구조적 복잡성:**

| 패턴 | 신호 | 단순화 |
|---------|--------|----------------|
| 깊은 중첩 (3단계 이상) | 제어 흐름을 따라가기 어려움 | 조건을 가드 절(guard clause)이나 헬퍼 함수로 추출 |
| 긴 함수 (50줄 이상) | 여러 책임 | 설명적인 이름의 집중된 함수들로 분리 |
| 중첩된 삼항 연산자 | 해석하려면 머릿속 스택이 필요 | if/else 체인, switch, 룩업 객체로 대체 |
| 불리언 매개변수 플래그 | `doThing(true, false, true)` | 옵션 객체나 별도의 함수로 대체 |
| 반복되는 조건문 | 여러 곳에 같은 `if` 검사 | 이름이 잘 붙은 판별 함수(predicate)로 추출 |

**명명과 가독성:**

| 패턴 | 신호 | 단순화 |
|---------|--------|----------------|
| 일반적인 이름 | `data`, `result`, `temp`, `val`, `item` | 내용을 설명하도록 이름 변경: `userProfile`, `validationErrors` |
| 축약된 이름 | `usr`, `cfg`, `btn`, `evt` | 약어가 보편적인 경우(`id`, `url`, `api`)가 아니면 온전한 단어 사용 |
| 오해를 부르는 이름 | 상태도 변경하는데 이름이 `get`인 함수 | 실제 동작을 반영하도록 이름 변경 |
| "무엇"을 설명하는 주석 | `count++` 위의 `// increment counter` | 주석 삭제 - 코드가 충분히 명확함 |
| "왜"를 설명하는 주석 | `// Retry because the API is flaky under load` | 유지 - 코드가 표현할 수 없는 의도를 담고 있음 |

**중복:**

| 패턴 | 신호 | 단순화 |
|---------|--------|----------------|
| 중복된 로직 | 여러 곳에 같은 5줄 이상 | 공유 함수로 추출 |
| 죽은 코드 | 도달할 수 없는 분기, 사용되지 않는 변수, 주석 처리된 블록 | 제거 (정말 죽은 코드인지 확인한 뒤) |
| 불필요한 추상화 | 아무 가치도 더하지 않는 래퍼 | 래퍼를 인라인하고 하부 함수를 직접 호출 |
| 과도하게 설계된 패턴 | 팩토리를 위한 팩토리, 전략이 하나뿐인 전략 패턴 | 단순하고 직접적인 접근으로 대체 |
| 중복된 타입 단언 | 이미 추론된 타입으로의 캐스팅 | 단언 제거 |

### 3단계: 변경을 점진적으로 적용한다

한 번에 하나의 단순화만 합니다. 변경할 때마다 테스트를 실행합니다. **리팩터링 변경은 기능이나 버그 수정 변경과 분리해서 제출합니다.** 리팩터링하면서 기능도 추가하는 PR은 두 개의 PR이므로 분리하십시오.

```
각 단순화마다:
1. 변경한다
2. 테스트 스위트를 실행한다
3. 테스트가 통과하면 → 커밋한다 (또는 다음 단순화로 계속한다)
4. 테스트가 실패하면 → 되돌리고 다시 생각한다
```

여러 단순화를 테스트하지 않은 하나의 변경으로 묶지 마십시오. 무언가 깨지면 어떤 단순화가 원인인지 알아야 합니다.

**500의 법칙:** 리팩터링이 500줄 넘게 건드린다면, 손으로 변경하지 말고 자동화(codemod, sed 스크립트, AST 변환)에 투자하십시오. 그 규모의 수작업 편집은 오류가 나기 쉽고 검토하기도 지칩니다.

### 4단계: 결과를 검증한다

모든 단순화가 끝난 뒤, 한 걸음 물러나 전체를 평가합니다.

```
전후를 비교할 것:
- 단순화된 버전이 정말로 이해하기 더 쉬운가?
- 코드베이스와 일치하지 않는 새로운 패턴을 들여왔는가?
- diff가 깔끔하고 검토 가능한가?
- 팀원이 이 변경을 승인하겠는가?
```

"단순화된" 버전이 이해하거나 검토하기 더 어렵다면 되돌리십시오. 모든 단순화 시도가 성공하는 것은 아닙니다.

## 언어별 지침

### TypeScript / JavaScript

```typescript
// 단순화: 불필요한 async 래퍼
// Before
async function getUser(id: string): Promise<User> {
  return await userService.findById(id);
}
// After
function getUser(id: string): Promise<User> {
  return userService.findById(id);
}

// 단순화: 장황한 조건부 대입
// Before
let displayName: string;
if (user.nickname) {
  displayName = user.nickname;
} else {
  displayName = user.fullName;
}
// After
const displayName = user.nickname || user.fullName;

// 단순화: 수동으로 배열 만들기
// Before
const activeUsers: User[] = [];
for (const user of users) {
  if (user.isActive) {
    activeUsers.push(user);
  }
}
// After
const activeUsers = users.filter((user) => user.isActive);

// 단순화: 중복된 불리언 반환
// Before
function isValid(input: string): boolean {
  if (input.length > 0 && input.length < 100) {
    return true;
  }
  return false;
}
// After
function isValid(input: string): boolean {
  return input.length > 0 && input.length < 100;
}
```

### Python

```python
# 단순화: 장황한 딕셔너리 만들기
# Before
result = {}
for item in items:
    result[item.id] = item.name
# After
result = {item.id: item.name for item in items}

# 단순화: 조기 반환으로 중첩된 조건문 정리
# Before
def process(data):
    if data is not None:
        if data.is_valid():
            if data.has_permission():
                return do_work(data)
            else:
                raise PermissionError("No permission")
        else:
            raise ValueError("Invalid data")
    else:
        raise TypeError("Data is None")
# After
def process(data):
    if data is None:
        raise TypeError("Data is None")
    if not data.is_valid():
        raise ValueError("Invalid data")
    if not data.has_permission():
        raise PermissionError("No permission")
    return do_work(data)
```

### React / JSX

```tsx
// 단순화: 장황한 조건부 렌더링
// Before
function UserBadge({ user }: Props) {
  if (user.isAdmin) {
    return <Badge variant="admin">Admin</Badge>;
  } else {
    return <Badge variant="default">User</Badge>;
  }
}
// After
function UserBadge({ user }: Props) {
  const variant = user.isAdmin ? 'admin' : 'default';
  const label = user.isAdmin ? 'Admin' : 'User';
  return <Badge variant={variant}>{label}</Badge>;
}

// 단순화: 중간 컴포넌트를 거치는 prop drilling
// Before — context나 컴포지션이 이것을 더 잘 해결하는지 고려하십시오.
// 이것은 판단이 필요한 사안입니다 - 표시해 두되, 자동으로 리팩터링하지 마십시오.
```

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|---|---|
| "동작하니까 건드릴 필요 없어" | 읽기 어려운 동작 코드는 깨졌을 때 고치기도 어렵습니다. 지금 단순화하면 앞으로의 모든 변경에서 시간을 아낍니다. |
| "줄이 적을수록 항상 더 단순해" | 한 줄짜리 중첩 삼항 연산자는 다섯 줄짜리 if/else보다 단순하지 않습니다. 단순함은 줄 수가 아니라 이해 속도의 문제입니다. |
| "이 무관한 코드도 빨리 단순화하자" | 범위 없는 단순화는 잡음 많은 diff를 만들고, 바꿀 의도가 없던 코드에서 회귀의 위험을 키웁니다. 집중을 유지하십시오. |
| "타입이 있으니 자체로 문서야" | 타입은 의도가 아니라 구조를 문서화합니다. 이름이 잘 붙은 함수는 타입 시그니처가 *무엇*을 설명하는 것보다 *왜*를 더 잘 설명합니다. |
| "이 추상화는 나중에 유용할지도 몰라" | 추측에 기반한 추상화를 보존하지 마십시오. 지금 쓰이지 않는다면 가치 없는 복잡성입니다. 제거하고 필요할 때 다시 추가하십시오. |
| "원래 작성자에게 이유가 있었을 거야" | 그럴 수도 있습니다. git blame을 확인하고 체스터턴의 울타리를 적용하십시오. 하지만 쌓인 복잡성에는 이유가 없는 경우가 많습니다. 압박 속에서 반복하다 남은 찌꺼기일 뿐입니다. |
| "이 기능을 추가하면서 리팩터링도 하자" | 리팩터링과 기능 작업을 분리하십시오. 뒤섞인 변경은 검토하고, 되돌리고, 이력에서 이해하기가 더 어렵습니다. |

## 위험 신호

- 통과시키려고 테스트를 수정해야 하는 단순화 (동작을 바꿨을 가능성이 높음)
- 원래보다 더 길고 따라가기 어려운 "단순화된" 코드
- 프로젝트 관례가 아니라 당신의 취향에 맞춰 이름을 바꾸는 것
- "코드가 더 깔끔해진다"는 이유로 오류 처리를 제거하는 것
- 완전히 이해하지 못한 코드를 단순화하는 것
- 많은 단순화를 하나의 크고 검토하기 어려운 커밋으로 묶는 것
- 요청받지 않았는데 현재 작업의 범위 밖에 있는 코드를 리팩터링하는 것

## 검증

단순화 작업을 마친 뒤:

- [ ] 기존 테스트가 수정 없이 모두 통과한다
- [ ] 새로운 경고 없이 빌드가 성공한다
- [ ] 린터/포매터가 통과한다 (스타일 회귀 없음)
- [ ] 각 단순화가 검토 가능한 점진적 변경이다
- [ ] diff가 깔끔하다 - 무관한 변경이 섞이지 않았다
- [ ] 단순화된 코드가 프로젝트 관례를 따른다 (CLAUDE.md 또는 그에 준하는 것과 대조해 확인)
- [ ] 어떤 오류 처리도 제거되거나 약화되지 않았다
- [ ] 죽은 코드가 남아 있지 않다 (사용되지 않는 import, 도달할 수 없는 분기)
- [ ] 팀원이나 검토 에이전트가 이 변경을 순수한 개선으로 승인할 것이다
