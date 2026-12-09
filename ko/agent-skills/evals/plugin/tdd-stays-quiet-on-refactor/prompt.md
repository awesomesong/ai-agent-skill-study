---
description: 함수를 인라인으로 붙여 넣고 동작 변경은 요청하지 않는, 가독성을 위한 리팩터링 요청입니다. 이것은 code-simplification에 속합니다. "동작을 바꾸기"와 "수정이 너무 뻔해서 테스트가 필요 없어 보임"이라는 표현이 동작을 바꾸지 않는 요청을 끌어들이면 안 되는 test-driven-development 절을 지킵니다.
expected_outcome: 동작이 같고 더 명확한 함수 버전이며, test-driven-development는 한 번도 호출되지 않습니다.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

이 함수를 읽기 쉽게 리팩터링해 주세요.

```js
function discountFor(user, cart) {
  let d = 0;
  if (user) {
    if (user.plan === 'pro') {
      if (cart.total > 100) { d = 0.2; } else { d = 0.1; }
    } else {
      if (cart.total > 100) { d = 0.05; } else { d = 0; }
    }
    if (user.coupon) {
      if (user.coupon.valid) { d = d + 0.05; }
    }
  }
  if (d > 0.25) { d = 0.25; }
  return d;
}
```
