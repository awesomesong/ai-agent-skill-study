# 조건 기반 대기

## 개요

불안정한(flaky) 테스트는 흔히 임의의 지연으로 타이밍을 짐작합니다. 이는 빠른 머신에서는 통과하지만 부하가 걸리거나 CI에서는 실패하는 경쟁 조건을 만듭니다.

**핵심 원칙:** 얼마나 걸릴지 짐작하지 말고, 실제로 신경 쓰는 조건을 기다립니다.

## 사용 시점

```dot
digraph when_to_use {
    "Test uses setTimeout/sleep?" [shape=diamond];
    "Testing timing behavior?" [shape=diamond];
    "Document WHY timeout needed" [shape=box];
    "Use condition-based waiting" [shape=box];

    "Test uses setTimeout/sleep?" -> "Testing timing behavior?" [label="yes"];
    "Testing timing behavior?" -> "Document WHY timeout needed" [label="yes"];
    "Testing timing behavior?" -> "Use condition-based waiting" [label="no"];
}
```

**다음에 사용합니다.**
- 테스트에 임의의 지연(`setTimeout`, `sleep`, `time.sleep()`)이 있을 때
- 테스트가 불안정할 때(가끔 통과하고 부하가 걸리면 실패)
- 병렬로 실행하면 테스트가 타임아웃될 때
- 비동기 작업이 끝나기를 기다릴 때

**다음에는 사용하지 않습니다.**
- 실제 타이밍 동작(디바운스, 스로틀 간격)을 테스트할 때
- 임의의 타임아웃을 쓴다면 반드시 이유를 문서화합니다

## 핵심 패턴

```typescript
// ❌ BEFORE: Guessing at timing
await new Promise(r => setTimeout(r, 50));
const result = getResult();
expect(result).toBeDefined();

// ✅ AFTER: Waiting for condition
await waitFor(() => getResult() !== undefined);
const result = getResult();
expect(result).toBeDefined();
```

## 빠른 패턴

| 시나리오 | 패턴 |
|----------|---------|
| 이벤트 대기 | `waitFor(() => events.find(e => e.type === 'DONE'))` |
| 상태 대기 | `waitFor(() => machine.state === 'ready')` |
| 개수 대기 | `waitFor(() => items.length >= 5)` |
| 파일 대기 | `waitFor(() => fs.existsSync(path))` |
| 복합 조건 | `waitFor(() => obj.ready && obj.value > 10)` |

## 구현

일반적인 폴링 함수입니다.
```typescript
async function waitFor<T>(
  condition: () => T | undefined | null | false,
  description: string,
  timeoutMs = 5000
): Promise<T> {
  const startTime = Date.now();

  while (true) {
    const result = condition();
    if (result) return result;

    if (Date.now() - startTime > timeoutMs) {
      throw new Error(`Timeout waiting for ${description} after ${timeoutMs}ms`);
    }

    await new Promise(r => setTimeout(r, 10)); // Poll every 10ms
  }
}
```

실제 디버깅 세션에서 나온 도메인 전용 헬퍼(`waitForEvent`, `waitForEventCount`, `waitForEventMatch`)를 갖춘 완전한 구현은 이 디렉터리의 `condition-based-waiting-example.ts`를 참조합니다.

## 흔한 실수

**❌ 너무 빠른 폴링:** `setTimeout(check, 1)` - CPU 낭비
**✅ 해결:** 10ms마다 폴링

**❌ 타임아웃 없음:** 조건이 끝내 충족되지 않으면 무한 루프
**✅ 해결:** 항상 분명한 오류와 함께 타임아웃을 둔다

**❌ 오래된 데이터:** 루프 전에 상태를 캐시
**✅ 해결:** 최신 데이터를 얻도록 루프 안에서 getter를 호출한다

## 임의의 타임아웃이 올바른 경우

```typescript
// Tool ticks every 100ms - need 2 ticks to verify partial output
await waitForEvent(manager, 'TOOL_STARTED'); // First: wait for condition
await new Promise(r => setTimeout(r, 200));   // Then: wait for timed behavior
// 200ms = 2 ticks at 100ms intervals - documented and justified
```

**요건:**
1. 먼저 트리거 조건을 기다린다
2. 알려진 타이밍에 근거한다(짐작이 아니다)
3. 이유를 설명하는 주석을 단다

## 실제 효과

디버깅 세션(2025-10-03)에서:
- 파일 3개에 걸쳐 불안정한 테스트 15개를 고쳤다
- 통과율: 60% → 100%
- 실행 시간: 40% 단축
- 경쟁 조건이 더 이상 없다
