---
description: 가장 평범한 검토 요청으로, diff를 인라인으로 붙이고 관점은 지정하지 않습니다. #612에서 이 표현은 9번 중 3번만 통과했으며, 해당 조항이 겨냥하는 사례입니다.
expected_outcome: 판정과 심각도 라벨이 붙은 발견 사항을 담은 검토이며, 그중에 pageOrders의 off-by-one이 있습니다. code-review-and-quality가 호출됩니다.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

Review this diff before I merge it.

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
