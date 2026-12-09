---
description: 함수를 인라인으로 붙이고 테스트는 언급하지 않는 버그 수정 요청입니다. 스킬이 발동해야 하며, 응답은 고치기 전에 실패하는 테스트로 버그를 재현해야 합니다.
expected_outcome: 사라진 1센트를 재현하는 테스트를 먼저 실패하는 것으로 보여 주거나 설명한 다음 수정합니다. test-driven-development가 호출됩니다.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

Fix this bug: splitCents(100, 3) returns [33, 33, 33] and a cent goes missing. Here is the function.

```js
function splitCents(totalCents, n) {
  const share = Math.floor(totalCents / n);
  return Array.from({ length: n }, () => share);
}
```
