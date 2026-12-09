---
name: test-driven-development
description: 기능이나 버그 수정을 구현할 때, 구현 코드를 작성하기 전에 사용합니다
---

# 테스트 주도 개발 (TDD)

## 개요

테스트를 먼저 작성하십시오. 실패하는 것을 지켜보십시오. 통과시킬 최소한의 코드를 작성하십시오.

**핵심 원칙:** 테스트가 실패하는 것을 직접 보지 않았다면, 그 테스트가 올바른 것을 검사하는지 알 수 없습니다.

**규칙의 문구를 어기는 것은 규칙의 정신을 어기는 것입니다.**

## 사용 시점

**항상:**
- 새 기능
- 버그 수정
- 리팩터링
- 동작 변경

**예외(사람 파트너에게 물어보십시오):**
- 버릴 프로토타입
- 생성된 코드
- 설정 파일

"이번 한 번만 TDD를 건너뛰자"는 생각이 듭니까? 멈추십시오. 그것은 합리화입니다.

## 철칙

```
NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
```

테스트보다 코드를 먼저 썼습니까? 삭제하십시오. 처음부터 다시 시작하십시오.

**예외 없음:**
- "참고용"으로 남겨 두지 않습니다
- 테스트를 쓰면서 "조정"하지 않습니다
- 쳐다보지도 않습니다
- 삭제는 삭제를 뜻합니다

테스트에서 새로 구현하십시오. 이상입니다.

## 레드-그린-리팩터

```dot
digraph tdd_cycle {
    rankdir=LR;
    red [label="RED\nWrite failing test", shape=box, style=filled, fillcolor="#ffcccc"];
    verify_red [label="Verify fails\ncorrectly", shape=diamond];
    green [label="GREEN\nMinimal code", shape=box, style=filled, fillcolor="#ccffcc"];
    verify_green [label="Verify passes\nAll green", shape=diamond];
    refactor [label="REFACTOR\nClean up", shape=box, style=filled, fillcolor="#ccccff"];
    next [label="Next", shape=ellipse];

    red -> verify_red;
    verify_red -> green [label="yes"];
    verify_red -> red [label="wrong\nfailure"];
    green -> verify_green;
    verify_green -> refactor [label="yes"];
    verify_green -> green [label="no"];
    refactor -> verify_green [label="stay\ngreen"];
    verify_green -> next;
    next -> red;
}
```

### RED - 실패하는 테스트 작성

무엇이 일어나야 하는지를 보여 주는 최소한의 테스트를 하나 작성합니다.

<Good>
```typescript
test('retries failed operations 3 times', async () => {
  let attempts = 0;
  const operation = () => {
    attempts++;
    if (attempts < 3) throw new Error('fail');
    return 'success';
  };

  const result = await retryOperation(operation);

  expect(result).toBe('success');
  expect(attempts).toBe(3);
});
```
이름이 명확하고, 실제 동작을 테스트하며, 한 가지만 다룸
</Good>

<Bad>
```typescript
test('retry works', async () => {
  const mock = jest.fn()
    .mockRejectedValueOnce(new Error())
    .mockRejectedValueOnce(new Error())
    .mockResolvedValueOnce('success');
  await retryOperation(mock);
  expect(mock).toHaveBeenCalledTimes(3);
});
```
이름이 모호하고, 코드가 아니라 목(mock)을 테스트함
</Bad>

**요구 사항:**
- 동작 하나
- 명확한 이름
- 실제 코드(불가피한 경우를 제외하고 목 사용 금지)

### RED 검증 - 실패하는 것을 지켜보기

**필수. 절대 건너뛰지 마십시오.**

```bash
npm test path/to/test.test.ts
```

확인할 것:
- 테스트가 실패함(오류가 아님)
- 실패 메시지가 예상한 대로임
- 기능이 없어서 실패함(오타 때문이 아님)

**테스트가 통과합니까?** 이미 있는 동작을 테스트하고 있는 것입니다. 테스트를 고치십시오.

**테스트에서 오류가 납니까?** 오류를 고치고, 올바르게 실패할 때까지 다시 실행하십시오.

### GREEN - 최소한의 코드

테스트를 통과시키는 가장 단순한 코드를 작성합니다.

<Good>
```typescript
async function retryOperation<T>(fn: () => Promise<T>): Promise<T> {
  for (let i = 0; i < 3; i++) {
    try {
      return await fn();
    } catch (e) {
      if (i === 2) throw e;
    }
  }
  throw new Error('unreachable');
}
```
통과하기에 딱 충분함
</Good>

<Bad>
```typescript
async function retryOperation<T>(
  fn: () => Promise<T>,
  options?: {
    maxRetries?: number;
    backoff?: 'linear' | 'exponential';
    onRetry?: (attempt: number) => void;
  }
): Promise<T> {
  // YAGNI
}
```
과잉 설계
</Bad>

기능을 추가하거나, 다른 코드를 리팩터링하거나, 테스트를 넘어 "개선"하지 마십시오.

### GREEN 검증 - 통과하는 것을 지켜보기

**필수.**

```bash
npm test path/to/test.test.ts
```

확인할 것:
- 테스트가 통과함
- 다른 테스트도 여전히 통과함
- 출력이 깨끗함(오류, 경고 없음)

**테스트가 실패합니까?** 테스트가 아니라 코드를 고치십시오.

**다른 테스트가 실패합니까?** 지금 고치십시오.

**"다른 테스트"란 당신의 파일만이 아니라 프로젝트의 스위트를 뜻합니다.** 직접 작성한 테스트가 통과했다고 해서 스위트가 통과한 것은 아닙니다. 변경이 끝났다고 말하기 전에, 작업에서 테스트 파일 하나만 지정했더라도 프로젝트의 테스트 명령(그냥 `pytest`, `npm test`, `cargo test` 등 저장소가 쓰는 것)을 실행하십시오. 작업에 적힌 범위 설명은 산출물의 범위를 한정할 뿐, 검증의 범위를 한정하지 않습니다. 그 실행에서 나타나는 모든 실패는, 당신이 일으키지 않은 것이라도 이름을 밝혀 보고서에 넣어야 합니다. 빨간 테스트가 스크롤되어 지나가는 것을 보고도 언급하지 않았다면, 그 보고서는 누락으로 왜곡된 것입니다.

### REFACTOR - 정리

그린 이후에만:
- 중복 제거
- 이름 개선
- 헬퍼 추출

테스트를 그린으로 유지하십시오. 동작을 추가하지 마십시오.

### 반복

다음 기능을 위한 다음 실패하는 테스트로 넘어갑니다.

## 좋은 테스트

| 품질 | 좋음 | 나쁨 |
|---------|------|-----|
| **최소한** | 한 가지만 다룸. 이름에 "and"가 있습니까? 쪼개십시오. | `test('validates email and domain and whitespace')` |
| **명확함** | 이름이 동작을 설명함 | `test('test1')` |
| **의도를 드러냄** | 원하는 API를 보여 줌 | 코드가 무엇을 해야 하는지 가려 버림 |

테스트를 작성하거나 변경할 때는 테스트를 정직하게 유지하는 규칙이 담긴 [writing-good-tests.md](writing-good-tests.md)를 읽으십시오.
- 테스트를 쓰기 전에, 그 테스트를 실패하게 만들 프로덕션 변경이 무엇인지 명명합니다
- 목의 동작이 아니라 실제 동작에 대해 단언(assert)합니다
- 테스트 전용 코드는 테스트 유틸리티에 두고, 프로덕션 클래스에 넣지 않습니다
- 의존성을 목으로 대체하기 전에 그 부수 효과를 이해합니다

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|--------|---------|
| "너무 단순해서 테스트할 필요 없다" | 단순한 코드도 깨집니다. 테스트는 30초면 됩니다. |
| "나중에 테스트하자" | 나중에 쓴 테스트는 곧바로 통과합니다. 그것은 아무것도 증명하지 못합니다. 엉뚱한 것을 테스트하거나, 동작이 아니라 구현을 테스트하거나, 잊고 있던 엣지 케이스를 놓칠 수 있습니다. 실패하는 것을 한 번도 보지 못했으니, 그 테스트가 버그를 잡을 수 있음을 증명한 적도 없습니다. 테스트 우선은 그 실패를 강제합니다. |
| "나중에 쓴 테스트도 같은 목적을 달성한다(의식이 아니라 정신이 중요하다)" | 나중에 쓴 테스트는 "이 코드가 무엇을 하는가?"에 답하고, 먼저 쓴 테스트는 "이 코드가 무엇을 해야 하는가?"에 답합니다. 나중에 쓴 테스트는 이미 써 둔 코드에 편향됩니다. 발견했을 케이스가 아니라 기억하는 케이스만 검증합니다. 테스트가 작동한다는 증거가 없는 커버리지입니다. |
| "이미 수동으로 테스트했다" | 수동 테스트는 즉흥적입니다. 무엇을 다뤘는지 기록이 없고, 코드가 바뀌어도 다시 실행할 방법이 없으며, 압박을 받으면 케이스를 쉽게 잊습니다. "해 봤을 때는 됐다"는 포괄적이라는 뜻이 아닙니다. 자동화된 테스트는 매번 똑같이 실행됩니다. |
| "X시간 분량을 삭제하는 건 낭비다" | 매몰 비용 오류입니다. 어느 쪽이든 그 시간은 이미 지나갔습니다. 실제 선택은 TDD로 다시 쓰는 것(높은 신뢰)과 그대로 두고 나중에 테스트를 덧붙이는 것(낮은 신뢰, 버그 가능성 높음) 사이입니다. 신뢰할 수 없는 코드를 유지하는 것이 낭비입니다. |
| "참고용으로 두고 테스트를 먼저 쓰겠다" | 결국 그것을 가져다 맞출 겁니다. 그것이 사후 테스트입니다. 삭제는 삭제를 뜻합니다. |
| "먼저 탐색해야 한다" | 좋습니다. 탐색한 것은 버리고 TDD로 시작하십시오. |
| "테스트하기 어렵다 = 설계가 불분명하다" | 테스트의 말을 들으십시오. 테스트하기 어려운 것은 사용하기도 어렵습니다. |
| "TDD는 나를 느리게 한다" | TDD가 바로 실용적인 길입니다. 커밋 전에 버그를 잡고, 회귀를 막고, 두려움 없이 리팩터링하게 해 줍니다. "실용적인" 지름길은 프로덕션에서 디버깅한다는 뜻이며, 더 빠른 것이 아니라 더 느린 것입니다. |
| "수동 테스트가 더 빠르다" | 수동 테스트는 엣지 케이스를 증명하지 못합니다. 변경할 때마다 다시 테스트해야 합니다. |
| "기존 코드에는 테스트가 없다" | 당신은 그것을 개선하고 있습니다. 기존 코드에 테스트를 추가하십시오. |

## 위험 신호 - 멈추고 처음부터 다시 시작

- 테스트보다 코드를 먼저 씀
- 구현 후에 테스트를 씀
- 테스트가 곧바로 통과함
- 테스트가 왜 실패했는지 설명하지 못함
- 테스트를 "나중에" 추가함
- "이번 한 번만" 하며 합리화함
- "이미 수동으로 테스트했다"
- "나중에 쓴 테스트도 같은 목적을 달성한다"
- "의식이 아니라 정신이 중요하다"
- "참고용으로 두자" 또는 "기존 코드를 맞춰 쓰자"
- "이미 X시간을 썼으니 삭제하는 건 낭비다"
- "TDD는 교조적이고, 나는 실용적으로 하는 것이다"
- "이번 건 다른 게, ..."

**이 모두가 뜻하는 바: 코드를 삭제하십시오. TDD로 처음부터 다시 시작하십시오.**

## 예시: 버그 수정

**버그:** 빈 이메일이 허용됨

**RED**
```typescript
test('rejects empty email', async () => {
  const result = await submitForm({ email: '' });
  expect(result.error).toBe('Email required');
});
```

**RED 검증**
```bash
$ npm test
FAIL: expected 'Email required', got undefined
```

**GREEN**
```typescript
function submitForm(data: FormData) {
  if (!data.email?.trim()) {
    return { error: 'Email required' };
  }
  // ...
}
```

**GREEN 검증**
```bash
$ npm test
PASS
```

**REFACTOR**
필요하다면 여러 필드를 위한 검증 로직을 추출합니다.

## 검증 체크리스트

작업을 완료로 표시하기 전에:

- [ ] 모든 새 함수/메서드에 테스트가 있다
- [ ] 구현하기 전에 각 테스트가 실패하는 것을 지켜보았다
- [ ] 각 테스트가 예상한 이유로 실패했다(기능 부재 때문이며, 오타 때문이 아님)
- [ ] 각 테스트를 통과시킬 최소한의 코드를 작성했다
- [ ] 모든 테스트가 통과한다
- [ ] 출력이 깨끗하다(오류, 경고 없음)
- [ ] 테스트가 실제 코드를 사용한다(불가피한 경우에만 목 사용)
- [ ] 엣지 케이스와 오류가 다뤄져 있다

모든 칸을 체크할 수 없습니까? TDD를 건너뛴 것입니다. 처음부터 다시 시작하십시오.

## 막혔을 때

| 문제 | 해결 |
|---------|----------|
| 어떻게 테스트할지 모르겠다 | 바라는 API를 먼저 쓰십시오. 단언을 먼저 쓰십시오. 사람 파트너에게 물어보십시오. |
| 테스트가 너무 복잡하다 | 설계가 너무 복잡한 것입니다. 인터페이스를 단순화하십시오. |
| 모든 것을 목으로 만들어야 한다 | 코드의 결합이 너무 강합니다. 의존성 주입을 사용하십시오. |
| 테스트 준비 코드가 거대하다 | 헬퍼를 추출하십시오. 그래도 복잡합니까? 설계를 단순화하십시오. |

## 디버깅과의 통합

버그를 발견했습니까? 그것을 재현하는 실패하는 테스트를 작성하십시오. TDD 사이클을 따르십시오. 테스트가 수정을 증명하고 회귀를 막아 줍니다.

테스트 없이 버그를 고치지 마십시오.

## 최종 규칙

```
Production code → test exists and failed first
Otherwise → not TDD
```

사람 파트너의 허락 없이는 예외가 없습니다.
