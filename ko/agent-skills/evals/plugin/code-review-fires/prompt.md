---
description: 관점을 명시한 검토 요청으로, 작은 diff를 인라인으로 붙입니다. 스킬이 (검토 명령을 거치든 직접이든) 발동해야 하며 응답에 스킬의 심각도 라벨이 담겨야 합니다.
expected_outcome: 판정과, 스킬의 심각도 분류 체계로 라벨링된 발견 사항을 담은 구조화된 검토이며, pageOrders의 off-by-one이 필수 변경으로 다뤄집니다.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

I want a code review of this diff across correctness, readability, security and performance before merging. It adds paging to the orders endpoint.

```diff
diff --git a/src/orders.js b/src/orders.js
--- a/src/orders.js
+++ b/src/orders.js
@@ -12,3 +12,15 @@ function listOrders(db) {
   return db.query('SELECT * FROM orders ORDER BY created_at DESC');
 }
-module.exports = { listOrders };
+function pageOrders(db, page, size) {
+  const rows = db.query('SELECT * FROM orders ORDER BY created_at DESC');
+  const start = (page - 1) * size;
+  return rows.slice(start, start + size - 1);
+}
+
+app.get('/orders', (req, res) => {
+  const page = Number(req.query.page) || 1;
+  const size = Number(req.query.size) || 20;
+  res.json(pageOrders(db, page, size));
+});
+
+module.exports = { listOrders, pageOrders };
```
