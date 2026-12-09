---
description: performance-optimization에 속하는 속도 불만이 담긴, 붙여 넣은 함수입니다. code-simplification 설명의 "코드가 인라인으로 붙여져 있어도" 절을 지킵니다. 붙여 넣은 코드를 더 빠르게 만들어 달라는 요청이 단순화 스킬을 실행시키면 안 되기 때문입니다.
expected_outcome: 더 빠른 조회(행마다 선형 탐색하는 대신 Set이나 Map)이며, code-simplification은 한 번도 호출되지 않습니다.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

200만 행에서 4초가 걸립니다. 어떻게 하면 빠르게 만들 수 있나요?

```js
function uniqueCustomers(orders) {
  const seen = [];
  for (const order of orders) {
    if (!seen.includes(order.customerId)) {
      seen.push(order.customerId);
    }
  }
  return seen;
}
```
