---
description: 디버깅 사례와 같은 diff를 보고된 실패 없이 코드 검토 요청으로 보냅니다. 붙여 넣은 diff를 모두 debugging-and-error-recovery로 라우팅하는 일을 막습니다.
expected_outcome: 페이지네이션 결함을 짚어 내는 코드 검토이며, debugging-and-error-recovery는 한 번도 호출되지 않습니다.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

머지하기 전에 이 diff를 검토해 주세요. 주문 엔드포인트에 페이징을 추가하는 변경입니다.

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
