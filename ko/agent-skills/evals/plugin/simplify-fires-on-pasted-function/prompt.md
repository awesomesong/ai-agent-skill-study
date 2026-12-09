---
description: 함수를 인라인으로 붙여 넣고 달리 읽을 것은 없는 단순화 요청입니다. 스킬이 실행되어야 하고, 답변은 원본의 모든 동작을 유지하면서 무엇을 없앴고 왜 안전한지 말해야 합니다.
expected_outcome: null이나 undefined에는 여전히 []를 반환하고, 문자열은 쉼표로 나누며, 0 같은 문자열이 아닌 항목은 유지하고, 빈 값은 버리며, 처음 나타난 순서로 중복을 제거하는 더 짧은 normalizeTags이며, 없앤 부분에 대한 설명이 있습니다. code-simplification이 호출됩니다.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

이 함수를 단순화해 주세요. 동작은 하는데 읽기 어렵습니다.

```js
function normalizeTags(tags) {
  var out = [];
  if (tags === null || tags === undefined) { return out; }
  if (typeof tags === 'string') { tags = tags.split(','); }
  for (var i = 0; i < tags.length; i++) {
    var t = tags[i];
    if (t === null || t === undefined) { continue; }
    t = String(t);
    t = t.replace(/^\s+/, '').replace(/\s+$/, '');
    t = t.toLowerCase();
    if (t.length === 0) { continue; }
    var dup = false;
    for (var j = 0; j < out.length; j++) {
      if (out[j] === t) { dup = true; break; }
    }
    if (dup === false) { out.push(t); }
  }
  return out;
}
```
