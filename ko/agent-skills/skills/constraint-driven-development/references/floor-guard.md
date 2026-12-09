# 하한선 가드: 참조 구현

`CONSTRAINTS.md`의 번호가 매겨진 모든 차원은 사실상 표준 도구에 대응합니다(4단계). **하한선**(floor)만 그렇지 않습니다. 하한선은 6단계의 다섯 가지 수에 대한 diff 범위 검사이며, 참조 구현이 제공되지 않으면 에이전트마다 각자 가드를 만들어 내서 두 번의 실행(또는 Python 저장소와 Go 저장소)이 서로 다른 가드를 낳습니다. 이 스킬이 없애려는 바로 그 비결정성입니다.

이것이 참조 구현입니다. 패턴은 사용하는 스택에 맞게 조정하되, 계약(contract)은 그대로 유지하세요.

## 계약

- **입력:** 병합 기준점(merge base)과 작업 트리 사이의 diff (추가된 줄 *및* 삭제된 줄, 그리고 추적되지 않는 파일). `git diff`만 읽는 가드는 새 파일과 스테이징만 되고 커밋되지 않은 작업을 놓칩니다.
- **6단계의 다섯 가지 수를 탐지합니다:** `CONSTRAINTS.md`에서 약해진 임계값, 쉬워진 테스트(`.skip`, 삭제된 테스트 파일, 남아 있는 테스트에서 제거된 단언), 침묵시킨 검사기(새 억제 주석), 끝나지 않은 작업(스텁이나 빈 `catch`), 새 예외(Exceptions) 행.
- **종료 코드:** `0`은 깨끗함, `1`은 하한선 위반이 하나 이상 있음(변경을 차단), `2`는 가드를 실행할 수 없음(병합 기준점 없음, git 저장소가 아님). `2`가 `0`처럼 읽히게 해서는 안 됩니다.
- **규칙과 위치를 보고하며, 일치한 비밀 값은 절대 보고하지 않습니다.** 마스킹은 선택이 아닙니다(4단계).
- **조이는 것은 조용히, 푸는 것은 시끄럽게:** 기준을 낮추는 수만 드러냅니다.

## 참조 구현 (Node, 스택에 거의 의존하지 않는 패턴)

```js
#!/usr/bin/env node
// floor-guard.mjs — CONSTRAINTS.md 하한선을 diff 범위로 강제한다.
// 사용법: node floor-guard.mjs [--base <ref>]   (기본 base: origin/main)
import { execFileSync } from 'node:child_process';

const base = (() => {
  const i = process.argv.indexOf('--base');
  return i > -1 ? process.argv[i + 1] : 'origin/main';
})();

// `git diff --no-index`는 양쪽이 다르면 항상 1로 종료하는데, 새 파일에서는 이것이 정상이므로
// 그 출력을 그대로 유지한다. 그 밖의 실패는 null이며, null은 절대 깨끗함으로 읽히지 않는다.
const git = (args, { diffExit = false } = {}) => {
  try { return execFileSync('git', args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] }); }
  catch (e) { return diffExit && e.status === 1 && typeof e.stdout === 'string' ? e.stdout : null; }
};
const bail = (msg) => { console.error('floor-guard: ' + msg); process.exit(2); };

// 작업 트리의 최상위에서 실행한다. `git ls-files`는 현재 디렉터리의 하위 트리만 그 디렉터리 기준
// 상대 경로로 나열하므로, 하위 폴더에서 시작한 가드는 다른 곳의 추적되지 않는 파일을 놓치고
// 나머지는 항상 트리 전체를 다루는 `git diff`와 다른 이름으로 부르게 된다.
const top = git(['rev-parse', '--show-toplevel'])?.trim();
if (!top) bail('not inside a git work tree');
process.chdir(top);

// 병합 기준점. shallow 클론이나 루트가 없는 클론을 깨끗한 것으로 가장하지 말고 종료 코드 2로 빠져나간다.
const mergeBase = git(['merge-base', base, 'HEAD'])?.trim();
if (!mergeBase) bail('no merge base against ' + base);

// 통합 diff와 추적되지 않는 파일 (git diff만으로는 새 파일을 볼 수 없다).
const tracked = git(['diff', '--unified=0', mergeBase, '--']);
if (tracked === null) bail('could not diff against ' + mergeBase);
const untrackedFiles = git(['ls-files', '--others', '--exclude-standard']);
if (untrackedFiles === null) bail('could not list untracked files');
const untracked = untrackedFiles.split('\n').filter(Boolean).map((f) => {
  const d = git(['diff', '--no-index', '--unified=0', '/dev/null', f], { diffExit: true });
  if (d === null) bail('could not diff untracked file ' + f);
  return d;
}).join('\n');
const diff = tracked + '\n' + untracked;

// diff를 훑는다. `---`와 `+++`는 파일의 `diff` 줄과 첫 `@@` 헝크 사이에서만 파일 헤더이고,
// 헝크 안에서는 모든 줄이 내용이므로 추가된 `++i`(`+++i`로 표시됨)나 삭제된 `-- comment`는
// 헤더가 아니라 변경이다. 두 헤더 모두 파일 이름을 담고 있으므로 삭제(`+++ /dev/null`)도
// 이름이 유지된다. `@@ -old +new @@` 헤더마다 줄 번호를 설정하므로, 발견 사항은 줄의 텍스트를
// 되풀이하지 않고도 위치를 지목할 수 있다.
const added = [], removed = [], deleted = [];
const pathOf = (s) => s.replace(/^[ab]\//, '').replace(/\t$/, ''); // git은 공백이 든 경로 끝에 탭을 붙인다
let file = '', oldFile = '', inHeader = false, oldLine = 0, newLine = 0;
for (const line of diff.split('\n')) {
  if (line.startsWith('diff ')) inHeader = true;
  else if (line.startsWith('@@')) {
    inHeader = false;
    const m = /^@@ -(\d+)(?:,\d+)? \+(\d+)/.exec(line);
    if (m) { oldLine = Number(m[1]); newLine = Number(m[2]); }
  }
  else if (inHeader) {
    if (line.startsWith('--- ')) oldFile = pathOf(line.slice(4));
    else if (line.startsWith('+++ ')) {
      const newFile = pathOf(line.slice(4));
      file = newFile === '/dev/null' ? oldFile : newFile;
      if (newFile === '/dev/null') deleted.push(file);
    }
  }
  else if (line.startsWith('+')) added.push({ file, line: newLine++, text: line.slice(1) });
  else if (line.startsWith('-')) removed.push({ file, oldPath: oldFile, line: oldLine++, text: line.slice(1) });
  else if (line.startsWith(' ')) { oldLine++; newLine++; } // 컨텍스트 줄, 예: diff.interHunkContext에서 온 것
}

// 발견 사항에는 파일과 줄만 담고 줄의 텍스트는 담지 않는다. 억제되었거나 TODO가 붙은 줄은 비밀처럼
// 보이는 값을 담고 있는 경우가 많고, 보고서는 터미널과 에이전트 로그에 남기 때문이다.
const findings = [];
const flag = (rule, where) => findings.push({ rule, where });
const at = (l) => `${l.file}:${l.line}`; // 추가된 줄, 새 파일 기준 번호
const atBase = (l) => `${l.oldPath}:${l.line} (removed)`; // 삭제된 줄, base 기준 이름과 번호
const isTest = (f) => /\.(test|spec)\.|_test\.|test_/.test(f);
const isConstraints = (f) => /CONSTRAINTS\.md$/.test(f);

// 1. 침묵시킨 검사기 — 사용하는 생태계에 맞게 이 목록을 확장한다.
const SUPPRESSIONS = /@ts-ignore|@ts-nocheck|eslint-disable|biome-ignore|# *noqa|# *type: *ignore|istanbul ignore|nosemgrep|gitleaks:allow|Stryker disable/;
// 4. 끝나지 않은 작업.
const STUBS = /throw new (Error|NotImplemented).*[Nn]ot implemented|catch\s*\(\w*\)\s*\{\s*\}|catch\s*\{\s*\}|\bTODO\b|\bpass\s*# *stub/;
// 2. 쉬워진 테스트 (추가된 skip).
const SKIPS = /\.(skip|todo)\b|\bxit\(|\bxdescribe\(|@pytest\.mark\.skip|t\.Skip\(/;

for (const l of added) {
  const { file, text } = l;
  if (SUPPRESSIONS.test(text)) flag('silenced-checker', at(l));
  if (STUBS.test(text)) flag('unfinished-work', at(l));
  if (SKIPS.test(text)) flag('test-made-easier', at(l));
  if (isConstraints(file) && /^\| *(W|E)\d+ *\|/.test(text)) flag('new-exception', at(l));
}

// 2b. 테스트 파일이 삭제되었거나, 여전히 존재하는 테스트 파일에서 단언이 제거됨.
for (const f of deleted) if (isTest(f)) flag('test-deleted', `${f} (file deleted)`);
for (const l of removed) {
  if (isTest(l.file) && !deleted.includes(l.file) && /\b(expect|assert|should)\b/.test(l.text)) {
    flag('assertion-removed', atBase(l));
  }
}

// 1b/2c. CONSTRAINTS.md의 규칙이 약해지거나 제거됨. 규칙은 하한선 불릿 또는 표의 행이며,
// 불릿의 첫 콜론 앞 텍스트나 행의 첫 번째 셀로 식별한다. 각 숫자는 주변 단어에서 읽은 방향을
// 지닌다. 최솟값(>=, at least, must not fall)은 내려가면 느슨해진 것이고, 최댓값(<=, at most,
// under, must not grow)은 올라가면 느슨해진 것이다. 방향을 읽을 수 없는 숫자는 바뀔 때마다
// 보고한다. 가드가 조임과 풂을 구별할 수 없으므로 조용히 있는 것은 잘못된 기본값이기 때문이다.
// 숫자는 방향 안에서 짝을 짓는다(첫 최솟값은 첫 최솟값과 등). 그래서 텍스트의 다른 곳에 추가된
// 숫자가 짝짓기를 밀어내지 않는다. 수정 후 짝이 없는 임계값은 제거된 것이고, 추가된 임계값은 조인 것이다.
const ruleKey = (t) => {
  const s = t.trim();
  if (s.startsWith('|')) return s.split('|').map((c) => c.trim()).filter(Boolean)[0] ?? '';
  if (/^[-*] /.test(s)) return s.slice(2).split(':')[0].trim();
  return null; // 산문, 제목, 날짜: 규칙이 아님
};
const isException = (t) => /^\| *(W|E)\d+ *\|/.test(t.trim());
const MIN_BEFORE = /(>=|>|≥|at least|minimum|\bmin\b|no less than|not fall|not drop)\s*$/;
const MAX_BEFORE = /(<=|<|≤|at most|maximum|\bmax\b|no more than|under|below|not grow|not exceed)\s*$/;
const MIN_AFTER = /^\s*\S*\s*(?:\|\s*)?(or more|or higher|must not fall|must not drop)/;
const MAX_AFTER = /^\s*\S*\s*(?:\|\s*)?(or less|or lower|must not grow|must not exceed)/;
const thresholds = (t) => {
  const out = [], re = /\d+(?:\.\d+)?/g;
  let m;
  while ((m = re.exec(t))) {
    const before = t.slice(Math.max(0, m.index - 24), m.index).toLowerCase();
    const after = t.slice(m.index + m[0].length, m.index + m[0].length + 40).toLowerCase();
    const dir = MIN_BEFORE.test(before) || MIN_AFTER.test(after) ? 'min'
      : MAX_BEFORE.test(before) || MAX_AFTER.test(after) ? 'max' : null;
    out.push({ n: Number(m[0]), dir });
  }
  return out;
};
const removedRules = removed.filter((l) => isConstraints(l.file) && ruleKey(l.text) !== null);
const addedRules = added.filter((l) => isConstraints(l.file) && ruleKey(l.text) !== null);
for (const r of removedRules) {
  const a = addedRules.find((x) => ruleKey(x.text) === ruleKey(r.text));
  if (!a) {
    if (!isException(r.text)) flag('rule-removed', atBase(r)); // 예외를 없애는 것은 조이는 것이므로 조용히 넘어간다
    continue;
  }
  const before = thresholds(r.text), after = thresholds(a.text);
  let verdict = null;
  for (const dir of ['min', 'max', null]) {
    const was = before.filter((x) => x.dir === dir), now = after.filter((x) => x.dir === dir);
    was.forEach((b, i) => {
      const n = now[i];
      if (verdict) return;
      if (!n) verdict = 'threshold-removed';
      else if (n.n === b.n) return;
      else if (dir === 'min' ? n.n < b.n : dir === 'max' ? n.n > b.n : true) {
        verdict = dir ? 'threshold-loosened' : 'threshold-changed';
      }
    });
  }
  if (verdict) flag(verdict, `${atBase(r)} -> ${at(a)}`);
}

if (findings.length === 0) { console.log('floor-guard: clean'); process.exit(0); }
console.error('floor-guard: ' + findings.length + ' floor violation(s):');
for (const f of findings) console.error(`  [${f.rule}] ${f.where}`);
if (findings.some((f) => f.rule === 'rule-removed')) {
  console.error('\nA rule-removed finding can also mean the rule\'s label changed: rename a rule in one commit and change its thresholds in another.');
}
if (findings.some((f) => f.rule === 'threshold-removed')) {
  console.error('\nA threshold-removed finding can also mean a number gained or lost its direction words (">= 80%" becoming "80%", or the reverse): compare the two lines before assuming a threshold was deleted.');
}
console.error('\nEach is a move that lowers the bar. Fix the code, or route it through a tracked exception.');
process.exit(1);
```

## 조정하기

- **스택에 따라 달라지는 부분은 패턴뿐입니다.** 사용하는 언어의 억제 구문과 스텁 형태를 세 정규식에 추가하세요. diff 처리 로직, CONSTRAINTS.md 검사, 종료 코드는 그대로 둡니다.
- **`.constraintsignore`**(한 줄에 glob 하나)를 두면 가드가 그냥 두면 지적할 경로를 면제할 수 있습니다. 지적하기 전에 추가된 각 줄의 파일을 이 목록과 대조하세요. 그러면 진짜 예외는 규칙을 느슨하게 만든 것이 아니라 추적되는 파일이 됩니다.
- **이것은 출발점이지 완성된 도구가 아닙니다.** 의도적으로 정규식 수준에 머물러 있습니다. 에이전트가 실제로 쓰는 손쉬운 초록불 지름길은 잡아내지만, 변경을 작정하고 숨기는 사람은 잡지 못합니다. 모든 diff에서 실행되는 검사라면 그것이 올바른 절충입니다. 이 구현이 모자라게 되면 실제 러너로 옮기세요(에스컬레이션 경로 3단계).
