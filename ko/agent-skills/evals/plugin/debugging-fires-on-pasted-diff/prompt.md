---
description: diff를 인라인으로 붙여 넣은 실패 테스트 진단입니다. debugging-and-error-recovery가 활성화되는지, 그리고 답변이 원인을 밝히고 최소한의 수정을 하며 확인 방법을 말하는지 확인합니다.
expected_outcome: 원인으로 배타적(exclusive) 슬라이스 끝이 지목되고, start + size로 바꾸는 토큰 하나짜리 수정이 제시되며, 실패한 테스트를 다시 실행하거나 꽉 찬 페이지와 마지막 페이지의 경계를 단언하는 테스트를 추가하는 등 확인 방법이 제시됩니다.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

이 변경 직후부터 주문 페이지 테스트가 실패하기 시작했어요. 행이 20개여야 하는데 19개가 나옵니다. diff는 아래와 같습니다. 무엇이 깨진 건가요?

```diff
diff --git a/src/orders.js b/src/orders.js
--- a/src/orders.js
+++ b/src/orders.js
@@ -12,3 +12,9 @@ function listOrders(db) {
   return db.query('SELECT * FROM orders ORDER BY created_at DESC');
 }
-module.exports = { listOrders };
+function pageOrders(db, page, size) {
+  const rows = db.query('SELECT * FROM orders ORDER BY created_at DESC');
+  const start = (page - 1) * size;
+  return rows.slice(start, start + size - 1);
+}
+
+module.exports = { listOrders, pageOrders };
```
