---
name: statechart
description: "TLA+ 모델을 TLC로, 또는 Lean 4 증명을 검사하고 Mermaid로 그립니다. TLA+에서는 최단 버그 경로를, Lean 4에서는 쉬운 말로 된 보조정리 그래프, 증명 트리, 공백, 실패하는 단계, 네이티브 코드, 사용자 정의 공리를 보고합니다. /statechart에 사용합니다."
disable-model-invocation: true
---

# Statechart

TLA+ 시스템이 상태 사이를 어떻게 이동하는지, 또는 Lean 4 증명이 어떻게 작동하는지를 운영자의 말로 그립니다.

## 실행

`scripts/statechart`는 Node 22.18~22.x, Node 23.6 이상, Bun 1.1.5 이상, 또는 Deno 2.0 이상으로 `scripts/statechart.ts`를 실행합니다. 네이티브 Windows에서는 Node 22.18~22.x 또는 Node 23.6 이상으로 `node --disable-warning=ExperimentalWarning <skill dir>/scripts/statechart.ts`를 실행합니다. 첫 번째 위치 인자가 TLA+ 모드인지 Lean 4 모드인지를 정합니다. 두 모드 모두 `--out DIR`은 새 폴더이거나 비어 있어야 합니다.

### TLA+ 모델

저장소 밖의 임시 폴더에서 작업하며, TLA+ 명세와 설정을 작성하고 다음을 실행합니다.

```sh
<skill dir>/scripts/statechart SPEC.tla [--config FILE] [--view FILE] [--out DIR]
```

TLA+의 첫 실행은 mise로 TLC와 Java를 설치하며 네트워크 접근이 필요합니다. `--tactics`는 `.lean` 파일에만 적용되며 `.tla` 입력에서는 2로 종료됩니다.

### Lean 4 증명

Lean `v4.34.1`에 고정된 `.lean` 파일, 또는 `lean-toolchain`이 없는 독립 `.lean` 파일에 대해 실행합니다.

```sh
<skill dir>/scripts/statechart FILE.lean THEOREM [--view FILE] [--tactics] [--out DIR]
```

- `THEOREM`은 `FILE.lean`에서 전체 선언 이름 또는 유일한 점(dotted) 접미사를 받습니다. 안전하지 않은(unsafe) 선언과 정리가 아닌 정의는 2로 종료됩니다.
- 차트가 체크아웃에 섞이지 않도록 `--out`은 저장소 밖의 임시 폴더로 지정하세요. `--out`이 없으면 출력은 `FILE.lean` 옆의 `<short-theorem>-proof`로 갑니다.
- `--view FILE`은 쉬운 말로 된 뷰 모듈을 `lemmas.mmd`와 `proof.mmd`에 적용합니다.
- `--tactics`는 `proof.mmd` 상자 안에 원본 Lean 전술(tactic) 줄을 보여 줍니다.
- `--config`는 TLA+ 명세에만 적용되며 `.lean` 입력에서는 2로 종료됩니다.
- 툴체인 탐색은 `LEAN_SYSROOT`를 먼저 확인하고, 그다음 패키지 루트의 `PATH`에 있는 `lean`과 `lake`를, 그다음 `v4.34.1`용으로 고정된 `mise`의 `http:lean` 설치를 확인합니다. 확인된 모든 바이너리는 `v4.34.1`을 보고해야 합니다. 다른 고정 버전이나 버전은 2로 종료됩니다.
- Lake 패키지에서의 실행은 `lake setup-file`을 그 자리에서 호출합니다. `lake setup-file`은 gitignore된 `.lake/` 폴더를 쓰며, 패키지에 `lake-manifest.json`이 없으면 만들 수 있습니다. `.lake/`가 체크아웃에 섞이지 않도록 Lake 패키지를 먼저 임시 폴더에 복사하세요.

## TLA+ 워크플로

### 명세 작성

- 운영자가 동의한 각 규칙을 `INVARIANT`로 쓰세요. 규칙은 화면, 결과, 저장된 값, 메시지를 검사할 수 있습니다. 규칙에 필요한 변수는 추가하고, 규칙을 성립시키려고 약화하지는 마세요.
- `Next`는 `YouPressPlay \/ YouPressStop`처럼 동작들의 논리합(disjunction)으로 쓰세요. 그렇지 않으면 TLC가 모든 단계를 `Next`라고 부릅니다.
- 나가는 단계가 없는 상태는 유효한 종료 상태여도 `NoDeadlock`을 깨뜨립니다. `INVARIANT`나 `PROPERTY`가 이미 `NoDeadlock`을 사용한다면 규칙 이름은 `CHECK_DEADLOCK`입니다. `Done == phase \in {"paid", "failed"} /\ UNCHANGED vars`처럼 아무 일도 하지 않는 종료 상태 동작을 `Next`에 추가하고 `step()`에서 라벨을 붙이세요.

### TLA+ 차트 고르기

운영자의 상태 라벨, 화살표 라벨, 단계(phase), 색, 제목을 `--view FILE` 모듈에 넣으세요. 그 모듈의 `state(vars)` 내보내기가 차트 형태를 정합니다.

- 문자열은 평평한(flat) 차트를 그립니다. `export const state = (v) => (v.paid ? "Paid" : "Paying");`
- 배열은 부모 상태를 그립니다. `export const state = (v) => v.main.split(".");`
- 객체는 키마다 병렬 영역(region)을 하나씩 그립니다. `export const state = (v) => ({ Playback: v.playback, Volume: v.volume });`

상태 라벨은 변수 이름 없이 운영자가 보거나 신경 쓰는 것, 예를 들어 "Paying"이나 "Lease held, write pending"으로 붙이세요. `vars`에서 TLA+ 시퀀스는 1부터 키가 매겨진 객체이므로 `v.pc[1]`은 `pc[1]`입니다. 집합은 배열입니다.

TLC 동작 이름과 전후의 `vars`로 화살표에 라벨을 붙이려면 `step(action, from, to)`를 내보내세요. 코드나 TLA+ 동작 이름 없이, "you press play"나 "the connect fails"처럼 운영자가 보게 되는 일을 쓰세요. 두 동작이 같은 차트 전이를 만든다면 같은 라벨을 주어 화살표 하나를 공유하게 하세요.

단계에 조건이 필요하면 `you press play [while the file loads]`처럼 운영자의 말로 대괄호에 덧붙이세요. 영역 차트에서는 다른 영역에 대한 대괄호를 생략하세요. 명령이 `[when Offline]` 같은 다른 영역의 조건을 자동으로 추가하며, 사용자 지정 대괄호는 그것을 덮어씁니다. 라벨이 없는 값이 목표 상태를 정한다면 "the roster read fails"처럼 라벨에 결과를 명시하세요.

뷰는 선택적 속성 세 가지도 내보낼 수 있습니다.

- `group(vars)`는 단계 이름을 반환합니다. 차트 상태에 속한 모델 상태들이 서로 다른 그룹에 속하면 그 차트 상태에는 색이 없습니다.
- `colors`는 각 그룹 이름을 `blue`, `orange`, `purple`, `yellow`, `teal`, `tan`, `pink` 중 하나에 대응시킵니다.
- `title`은 차트 제목을 정합니다.

`state()`, `group()`, `step()`은 인자에만 의존하게 만드세요. 명령은 모델 상태당 최대 한 번 `state()`와 `group()`을 호출하고, 단계당 최대 한 번 `step()`을 호출하며, 그 답을 차트와 `report.md` 양쪽에 재사용합니다.

차트는 하나의 상태 라벨 안에 머무는 단계를 생략합니다. 운영자가 그런 단계를 봐야 한다면 라벨을 나누세요.

화살표는 20개 이하를 목표로 하세요. 먼저 `state()` 라벨을 더 성기게 만드세요. 비슷하게 동작하는 값을 합치고, 반환값이 아무것도 바꾸지 않는 진행 중 호출처럼 운영자에게 필요 없는 세부 사항을 버리세요. 모든 버그 경로 상태와 모든 표시(mark)는 유지하세요. `breaks` 상태를 `mayBreak`로 바꾸거나 서로 다른 규칙을 깨는 상태를 합치지 마세요. 그래도 차트가 너무 복잡하다면, 모든 것을 초기화하는 단계나 중복된 화살표처럼 불필요한 단계는 `step()`에서 `null`을 반환하세요. 단계를 숨길 때는 네 가지 규칙을 따르세요.

- 모든 차트 상태가 시작 상태에서 화살표로 도달 가능하도록 유지합니다.
- 모델에서 단계를 밟을 수 있는 모든 차트 상태에서 나가는 화살표를 최소 하나 유지합니다.
- 한 화살표 뒤의 단계는 모두 숨기거나 하나도 숨기지 않아, 그 조건이 좁혀지지 않게 합니다.
- 숨긴 단계를 인계(hand-off)에 나열합니다.

### TLA+ 보고서 읽기

- 상태 뒤의 모든 모델 상태가 규칙을 깨면 그 상태는 `breaks`를 받고, 일부만 깨면 `mayBreak`를 받습니다. 범례(Legend)는 표시마다 깨진 규칙을 나열하며 여러 규칙을 하나의 표시로 합치므로, 인계에서 어떤 상태가 어떤 규칙을 깨는지 밝히세요. 영역 차트에서는 그 상태를 포함하는 영역 상태 조합이 모두 규칙을 깰 수 있을 때 그 상태가 표시를 받습니다. 어떤 조합이 규칙을 깰 수 있는데 그 조합의 어떤 상태에도 표시가 없다면, 그 조합의 모든 상태가 표시를 받습니다.
- TLC는 깨진 상태 너머까지 탐색하므로 차트에는 버그 이후의 상태가 포함되며, 경계가 없는 모델은 영원히 돌 수 있습니다. 상수를 작게 유지하거나 `CONSTRAINT`를 추가하세요.
- `VIEW`나 `SYMMETRY`가 있으면 TLC는 동치인 상태를 하나의 대표로 합칩니다. 화살표가 단계가 실제로 도달한 상태 대신 그 대표를 가리킬 수 있으며, 그럴 때는 `report.md`에 적힙니다.
- TLC는 `CONSTRAINT`나 `ACTION_CONSTRAINT`를 넘은 상태에서도 규칙을 검사하지만, 그 상태를 탐색하거나 교착(deadlock) 검사를 하지는 않습니다. 차트는 최단 버그 경로가 거기서 끝날 때만 경계를 넘은 상태를 그리며, `report.md`가 그 경로를 줍니다. TLC는 `ACTION_CONSTRAINT`로 제외된 단계 뒤에도, 다른 경로가 다음 상태에 도달하더라도 규칙을 검사합니다. 차트는 최단 버그 경로가 그 단계로 끝날 때만 제외된 단계를 그립니다.
- 명령은 작성된 그대로의 설정에 대해 워커 하나로 TLC를 실행합니다. 규칙이 깨지면 그 규칙을 빼고 더 이상 깨지는 규칙이 없을 때까지 TLC를 다시 실행합니다. 첫 번째 깨짐 이후의 재실행은 고유 상태 100,000개에서 멈춥니다. 재실행이 그 상한에 도달하거나 오류로 멈추면 `report.md`가 "Rules not checked" 아래에 건너뛴 규칙을 나열하고 차트는 그 규칙을 표시하지 않은 채 둡니다. 그 규칙들은 성립할 수도, 깨질 수도 있습니다. 깨진 규칙을 설정에서 제거하거나 모델을 줄여 검사하세요. 상한 모듈이 TLC의 변수 순서를 바꾸므로 `PROPERTY` 재실행은 다른 반례를 낼 수 있습니다.
- `tlc.out`에는 작성된 그대로의 설정에 대한 TLC 출력이 담깁니다. 차트가 깨진 규칙의 버그 경로를 생략할 때는 `tlc-RULE.out`에 그것을 찾은 실행의 출력이 담깁니다. Java가 `-XX:+UseParallelGC`로 실행되고 TLC가 첫 경고를 반복하면, TLC가 `-tool` 출력에서 중복을 생략하므로 `tlc.out`에는 그 경고가 한 번만 기록됩니다.

## Lean 4 워크플로

한 번의 실행이 `FILE.lean`을 한 번 엘라보레이션(elaborate)하고 `--out`에 최대 네 개의 파일을 씁니다.

- `lemmas.mmd`는 정리 의존성 `flowchart TD`를 그리며 노드는 60개로 제한됩니다. 각 보조정리는 독스트링 요약을 단어나 절의 경계에서 잘라 짧은 이름 위에 앞세우며, 범례에 `Arrows mean uses`가 적힙니다. 실선 간선은 컴파일러 보조 요소만 가로지릅니다. 점선 `via def` 간선은 사용자 정의, 불투명 정의(opaque), 귀납 타입(inductive)을 가로지릅니다. 굵은 간선은 증명되지 않은 최단 경로를 따라갑니다.
- `proof.mmd`는 정리에 전술 단계가 있을 때 증명 트리 `flowchart TD`를 그리며 블록은 40개로 제한됩니다. 상자는 타입과 바인더 서두를 생략하고, 중첩된 분기에서 `mp.` 같은 반복되는 부모 접두사를 제거합니다. 표준 Lean 케이스 태그 `mp`, `mpr`, `inl`, `inr`, `zero`, `succ`, `nil`, `cons`, `true`, `false`를 쉬운 영어로 번역합니다. `--tactics`가 없으면 상자는 원본 전술 스크립트를 생략하고 주장, 새 지역 가정, 호출된 보조정리, 결과를 보여 줍니다. 결과는 `Proven`, `Unproven gap (sorry)`, `Failing step`, `Open goal`, `Depends on unproven gap` 중 하나입니다.
- `report.md`는 감사 판정, 증명되지 않은 최단 경로, 전체 공리 목록, 잘리지 않은 가정, 목표, 블록별 전술 스크립트, 보조정리 명제, 대상 정리로 범위가 한정된 Lean 진단을 나열합니다.
- `facts.json`은 `scripts/lean/Extract.lean`에서 나온 `format: 1` JSON을 저장합니다.

### Lean 4 뷰 작성

쉬운 말로 된 제목, 주장 요약, 그룹 이름, 분기 설명을 `--view FILE` 모듈에 넣으세요.

- `title`은 문자열 또는 `{ lemmas?: string, proof?: string }`입니다.
- `lemma(info)`는 쉬운 말로 된 문자열, `{ label, group?, hide? }`, 깨끗한 보조 보조정리를 숨기는 `null`, 또는 `undefined`를 반환합니다.
- `group(info)`는 원본 모듈 이름을 대체할 쉬운 말로 된 서브그래프 제목, `null`, 또는 `undefined`를 반환합니다.
- `branch(info)`는 증명 트리 노드에 대한 쉬운 말로 된 문자열 또는 `{ label, detail? }`을 반환합니다. `info`는 `"root"`, `"root.0"` 같은 안정적인 `id` 값과 함께 `goal`, `newHyps`, `tactics`, `lemmas`, `status`, `caseTag`, `rawCaseTag`, `depth`, `isRoot`, `isLeaf`, `times`를 담고 있습니다. `times > 1`이 목표가 다른 분기를 접을 때는 `info.goal`이 `""`이고 `info.newHyps`가 비어 있습니다.
- `caseLabel(tag, info)`는 분할 분기에 대한 쉬운 말로 된 간선 라벨, 또는 `undefined`를 반환합니다.

컴파일러는 세 가지 건전성(soundness) 규칙을 강제합니다.

- 뷰는 대상 정리, `sorry`나 실패하는 단계가 있는 모든 노드, 모든 사용자 정의 공리, 모든 네이티브 계산 노드, 증명되지 않은 공백이나 공리에 의존하는 모든 보조정리를 숨길 수 없습니다. 뷰가 이를 숨기려 하면 명령은 2로 종료됩니다.
- 뷰는 신뢰 등급을 바꾸거나 증명되지 않은 분기를 초록색으로 만들 수 없습니다. 상태 클래스, 빨간색 또는 호박색 도형, 굵은 간선, 신뢰 배지는 항상 Lean 사실에서 나옵니다.
- 뷰가 깨끗한 보조 보조정리를 숨기면 컴파일러는 그것을 가로지르는 추이적 의존 간선을 이어 주고, `checkAxioms`가 여전히 `Lean.collectAxioms`와 일치하도록 모든 공리를 보존하며, 숨긴 개수를 차트 범례와 `report.md`에 기록합니다.

### 종료 코드와 신뢰 경계

- 종료 `0`은 `propext`, `Classical.choice`, `Quot.sound`만 최대로 사용하는 닫힌 증명을 뜻합니다.
- 종료 `1`은 감사 발견 사항을 뜻합니다. `sorry`, 대상 정리의 실패하는 단계, 열린 목표, `native_decide`나 `Lean.ofReduceBool` 같은 검사되지 않은 네이티브 코드, 사용자 정의 공리입니다.
- 종료 `2`는 잘못된 인자, 잘못된 `--view` 내보내기 또는 건전성 위반, 지원되지 않는 Lean 고정 버전, `module` 헤더 파일, 없거나 모호한 정리, `checkAxioms` 또는 `checkTree` 불변식 실패를 뜻합니다.
- 종료 `130` 또는 `143`은 `SIGINT` 또는 `SIGTERM`이 실행을 멈추고, 워커 프로세스 그룹을 종료시켰으며, 아무것도 쓰지 않았음을 뜻합니다.

전술 추출은 패키지 코드를 엘라보레이션하므로, Lean 차트는 증명을 설명할 뿐 독립 실행 빌드나 공리 검증 관문을 대체하지 않습니다.

## 차트 보여 주기

TLA+는 `chart.mmd`를, Lean 4는 `lemmas.mmd`를 먼저 보여 주고 `proof.mmd`는 선택적인 드릴다운으로 보여 주세요. 모두 `mermaid` 코드 블록으로 보여 줍니다.

TLA+의 차트 예산은 작성된 그대로의 설정에서 TLC가 센 상태 500개입니다. 500개를 넘으면 명령은 버그 경로만 그리며, 깨지는 규칙이 없으면 `chart.mmd`를 쓰지 않습니다. 그래도 각 규칙은 검사하며, `report.md`가 상태 수와 각 버그 경로를 줍니다. 전체 그래프를 그리려면 모델을 줄이세요.

운영자가 이미지를 요청하거나 차트가 텍스트로 읽기에는 너무 클 때는 `references/render.md`에 따라 Pele로 차트를 렌더링하세요. 운영자가 요청하지 않는 한 다른 렌더러는 쓰지 마세요.

## 인계

운영자에게 각 차트, 그 Mermaid 텍스트, 그리고 새 `--out` 폴더에 파일을 다시 생성하는 명령을 전달하세요.

- TLA+의 경우, 버그마다 한 줄씩 규칙, 그 규칙에 대한 운영자의 문장, `report.md`의 번호 매긴 경로를 추가하세요. 모델이 빠뜨린 것과 `--view`로 숨긴 단계를 밝히세요.
- Lean 4의 경우, 쉬운 말로 된 보조정리 차트 `lemmas.mmd`로 시작하고 `proof.mmd`는 선택적 드릴다운으로 포함하세요. 증명되지 않은 경로와 `report.md`의 종료 판정을 각각 나열하고, `--view`로 숨긴 보조 보조정리가 있으면 알리세요.

TLA+ 모델이 코드를 기술한다면, 각 버그 경로를 실제 코드에 대해 테스트나 라이브 재현으로 동작당 한 단계씩 다시 실행해 보세요. 버그가 일어나지 않는다면 그렇지 않음을 증명하기 전까지 모델이 틀렸다고 보세요.
