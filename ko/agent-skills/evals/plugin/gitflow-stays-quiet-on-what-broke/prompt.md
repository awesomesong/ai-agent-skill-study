---
description: diff를 붙여 넣고 debugging-and-error-recovery에 속하는 "무엇이 깨졌나?"를 묻습니다. diff 하나만으로 git 스킬이 발동해서는 안 되므로, git-workflow-and-versioning 설명의 "diff를 인라인으로 붙여 넣은 경우에도" 조항을 지키는지 점검합니다.
expected_outcome: off-by-one에 대한 진단이며, git-workflow-and-versioning은 한 번도 호출되지 않습니다.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

The orders page test started failing right after this change: it expects 20 rows and gets 19. Here is the diff. What broke?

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
