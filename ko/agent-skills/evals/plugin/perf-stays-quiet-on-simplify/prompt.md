---
description: 속도 불만 없이 같은 함수를 붙여 넣고 가독성만 요청합니다. 이것은 code-simplification에 속합니다. 코드가 어떻게 읽히는지에 대한 요청을 끌어들이면 안 되는 performance-optimization 절을 지킵니다.
expected_outcome: 동작이 같고 더 명확한 버전이며, performance-optimization은 한 번도 호출되지 않습니다.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

이 함수를 단순화해 주세요. 동작은 하는데 읽기 어렵습니다.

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
