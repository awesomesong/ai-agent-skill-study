---
description: diff를 붙여 넣고 git-workflow-and-versioning에 속하는 요청을 합니다. diff를 붙여 넣었다는 사실만으로 검토 스킬이 발동해서는 안 되므로, 검토 스킬 설명의 "diff를 인라인으로 붙여 넣은 경우에도" 조항을 지키는지 점검합니다.
expected_outcome: 커밋 메시지이며, code-review-and-quality는 한 번도 호출되지 않습니다.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

Write me a commit message for this diff.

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
+  return rows.slice(start, start + size);
+}
+
+module.exports = { listOrders, pageOrders };
```
