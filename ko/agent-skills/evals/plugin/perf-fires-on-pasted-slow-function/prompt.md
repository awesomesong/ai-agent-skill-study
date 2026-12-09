---
description: 느린 함수를 인라인으로 붙여 넣고 실행할 것은 없는 속도 불만입니다. 스킬이 실행되어야 하고, 답변은 병목을 고치면서 변경을 유지하기 전에 옛 버전과 새 버전을 같은 데이터로 시간 측정하라고 말해야 합니다.
expected_outcome: 주문마다 수행하는 선형 seen.includes 탐색이 비용으로 지목되고 처음 본 순서를 유지하는 Set으로 교체되며, 변경을 유지하기 전에 같은 200만 행 입력으로 옛 버전과 새 버전의 시간을 재서 확인합니다. performance-optimization이 호출됩니다.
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
