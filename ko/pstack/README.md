# pstack

저는 [poteto](https://x.com/poteto)입니다. 대통령도 CEO도 아니지만 Meta, Netflix, Cursor에서 수백만 줄의 코드를 다뤄 왔습니다. React 코어 팀에서 React Compiler를 만들고 유지하는 일도 하고 있습니다.

AI가 슬롭(slop) 코드를 너무 많이 쓴다는 인식이 퍼지고 있습니다. 저도 동의합니다. 저는 슬롭을 만드는 스무 명짜리 팀처럼 출시하고 싶지 않습니다. 품질 없는 처리량은 제가 지향하는 목표가 아닙니다. 빨리 가고 싶다면 먼저 깊이 파고드세요.

**pstack은 제 대답입니다.** 제가 Cursor에서 높은 품질의 코드를 출시하려고 매일 쓰는 바로 그 스킬들입니다. Cursor를 진짜 엔지니어링 팀으로 만들어 줍니다. 목표는 코드 줄 수를 늘리는 것이 아니라 오히려 그 반대입니다. pstack은 더 적게, 그러나 더 높은 품질의 코드를 쓰도록 돕습니다.

**pstack은 두려움 없는 병렬성을 줍니다.** 에이전트 하나에 깊이 들어가 좋고 검증 가능한 코드를 쓰리라고 믿을 수 있다면, 확신을 가지고 진짜 병렬로 일할 수 있습니다. `poteto-mode`로 에이전트를 여러 개 띄우고, 이들이 엄격한 엔지니어링 원칙을 적용해 일하리라고 믿으세요.

**Cursor는 모든 장점을 한데 모아 줍니다.** 최첨단 모델마다 강점과 약점이 있습니다. pstack과 함께 어떤 모델이든 쓰세요. 실제로 제 스킬 가운데 상당수는 모델마다 다른 강점을 살리려고 멀티 모델 워크플로를 씁니다.

포크하세요. 개선하세요. 나만의 것으로 만드세요. PR은 언제나 환영합니다!

## 설치

```bash
/add-plugin pstack
```

Claude Code에서는 다음과 같이 합니다.

```bash
/plugin marketplace add cursor/plugins
/plugin install pstack@cursor-plugins
```

Claude Code는 서드파티 마켓플레이스의 자동 업데이트를 꺼 두므로 pstack은 설치한 버전에 머뭅니다. 켜려면 `/plugin`을 실행해 **marketplaces** 탭을 열고 `cursor-plugins`를 선택한 다음 **enable auto-update**를 고르세요. 한 번만 직접 업데이트하려면 `claude plugin update pstack@cursor-plugins`를 실행하세요.

Claude Code는 플러그인 명령과 에이전트에 접두어를 붙이므로 `/poteto-mode`는 `/pstack:poteto-mode`가 됩니다. [Claude Code 어댑터](./docs/harness/claude-code.md)가 나머지 모든 Cursor 이름의 대응을 정리해 두었습니다. Claude Code에서는 `/pstack:setup-pstack`이 모델 선택을 `~/.claude/rules/pstack-models.md`에 기록하며, bugbot이나 automations처럼 Cursor 전용 기능이 필요한 단계는 한 줄 메모를 남기고 건너뜁니다.

Claude Code는 저장소 루트의 [`harness/pstack/`](https://github.com/cursor/plugins/tree/main/harness/pstack)에서 이 readme와 가이드를 포함해 생성된 pstack 사본을 설치합니다. pstack을 바꾼 뒤에는 저장소 루트에서 `node scripts/generate-pstack-harness-trees.mjs`를 실행하고 결과를 커밋하세요. 생성된 사본이 최신이 아니면 CI가 실패합니다.

## 시작하기

두 단계입니다.

1. [`/setup-pstack`](./skills/setup-pstack/SKILL.md)을 실행해 추론 예산을 고르고 쓸 모델을 선택합니다.
2. 엄밀함이 필요한 일을 할 때마다 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)를 씁니다.

처음이라면 [pstack 가이드](./docs/guide/README.md)가 설정과 프롬프트 작성부터 검증과 야간 실행까지 첫 실제 작업을 차근차근 안내합니다. 막혔거나 어떤 스킬이 맞는지 모르겠다면 [`/poteto-help`](./skills/poteto-help/SKILL.md)에 물어보세요.

이게 전부입니다. 나머지 스킬은 상황에 따라 쓰는 것이고, 모드 스킬이 필요할 때 대신 사용해 줍니다. 기본 설정에서는 코드 위임(기능, 리팩터링, 버그 수정, 성능, hillclimb), 산문, 판단이 xhigh의 opus 5.5로 가며, 어떤 역할도 xhigh를 넘겨 실행되지 않습니다. 검토 패널 밖에서는 fable 5.2를 직접 지정하거나 같은 지시서로 opus 5.5를 두 번 돌려 실패한 뒤에만 실행합니다. 기본 패널은 fable 5.2 / opus 5.5 / gemini 4 neon입니다. [`/setup-pstack`](./skills/setup-pstack/SKILL.md)으로 무엇이든 바꿀 수 있습니다.

## 사용법

작업을 시작할 때 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)를 씁니다. 요청을 읽고, 여러 플레이북 중에서 하나를 고르고, 단계가 필요로 할 때 다른 스킬을 실행합니다.

작업을 입력하기 전에 `/` 메뉴에서 `/poteto-mode`를 골라, Cursor가 메시지에 스킬을 붙이게 하세요.

### 그냥 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)를 쓰세요

이 스킬이 주된 지름길입니다. 에이전트가 엄밀한 엔지니어링 작업을 해 주기를 바랄 때마다 저는 이것을 씁니다. 스물두 개의 플레이북이 딸려 있습니다.

```
/poteto-mode this pr has a subtle bug where the scroll drifts every 750ms even when idle. repro
first, then fix and verify.
```

```
/poteto-mode i'm going to bed. land the stack even if ci flakes. i want everything merged by
morning.
```

<details>
<summary>스물두 개의 플레이북</summary>

| 플레이북 | 용도 |
|---|---|
| [investigation](./skills/poteto-mode/playbooks/investigation.md) | 읽기 전용 질문. x는 어떻게 동작하는지, y는 왜 이렇게 만들어졌는지, 확실한지. |
| [bug fix](./skills/poteto-mode/playbooks/bug-fix.md) | 결함을 재현하고, 근본 원인을 찾고, 런타임 증거로 고칩니다. |
| [perf](./skills/poteto-mode/playbooks/perf-issue.md) | 측정된 느림을 추적하고 기준선과 비교해 개선합니다. |
| [hillclimb](./skills/poteto-mode/playbooks/hillclimb.md) | 목표를 향해 지표 하나를 과학적으로 꾸준히 개선합니다. 가설을 반복하며 전후를 측정하고, 채택한 개선마다 커밋 하나를 남깁니다. |
| [runtime forensics](./skills/poteto-mode/playbooks/runtime-forensics.md) | 계측 정보로 실시간 증상(누수, 유휴 CPU 공회전, 글리치)을 진단합니다. |
| [trace forensics](./skills/poteto-mode/playbooks/trace-forensics.md) | 캡처한 프로파일링 산출물(cpuprofile, trace, spindump, 힙 스냅샷)을 진단합니다. |
| [feature](./skills/poteto-mode/playbooks/feature.md) | 이름 붙인 데이터 형태에서 출발해 만드는 새 동작이나 바뀐 동작. |
| [refactoring](./skills/poteto-mode/playbooks/refactoring.md) | 동작을 보존하는 구조나 형태의 변경. |
| [prototype](./skills/poteto-mode/playbooks/prototype.md) | 설계나 동작 결정을 싸게 내리거나, 관찰로 경험적 갈림길을 가리기 위한 버리는 스케치. |
| [visual parity](./skills/poteto-mode/playbooks/visual-parity.md) | 두 구현 사이의 픽셀 단위 UI 동등성. |
| [authoring a skill](./skills/poteto-mode/playbooks/authoring-a-skill.md) | SKILL.md를 쓰거나 고치기. |
| [eval](./skills/poteto-mode/playbooks/eval.md) | 스킬이나 프롬프트 변경이 에이전트 동작에 미치는 영향을 블라인드로 테스트합니다. |
| [babysit](./skills/poteto-mode/playbooks/babysit.md) | PR이나 스택을 머지 가능한 상태까지 끌고 갑니다: 충돌, 검토 스레드, CI. |
| [shipping](./skills/poteto-mode/playbooks/shipping.md) | 통과한 스택을 독립적으로 검증한 뒤, 검증된 연속 구간을 기본적으로 GitHub를 통해(가능하면 origin으로) 아래에서부터 랜딩합니다. |
| [autonomous run](./skills/poteto-mode/playbooks/autonomous-run.md) | 멈추지 않고 긴 작업을 끝까지 끌고 갑니다. |
| [autopilot-full](./skills/poteto-mode/playbooks/autopilot-full.md) | PR마다 담당자 한 명을 두고 독립적인 PR들을 머지까지 진행합니다. 스웜이 코드가 준비된 각 head를 검증하고, 패치에 가해지는 이후의 모든 변경은 새로 검사합니다. |
| [autopilot-stack](./skills/poteto-mode/playbooks/autopilot-stack.md) | 머지가 없는 autopilot-full. 운영자가 검토하고 랜딩할 PR을 만들고 검증하며, PR은 그것이 기반으로 삼는 PR 위에만 쌓습니다. |
| [session pickup](./skills/poteto-mode/playbooks/session-pickup.md) | 이전 에이전트의 진행 중인 작업을 재개하거나 넘겨받습니다. |
| [pause safely](./skills/poteto-mode/playbooks/pause-safely.md) | 나중에 재개할 수 있도록 진행 중인 작업을 깔끔하게 중단합니다. |
| [multi-phase plan](./skills/poteto-mode/playbooks/multi-phase-plan.md) | 여러 단계나 쌓인 PR에 걸치는 작업. |
| [worktree cleanup](./skills/poteto-mode/playbooks/worktree-cleanup.md) | 머지됐거나 버려진 워크트리와 오래된 iOS 시뮬레이터를 안전장치를 걸고 정리해 디스크를 확보합니다. |
| [opening a pr](./skills/poteto-mode/playbooks/opening-a-pr.md) | 작고 순서가 있는 커밋들로, 컨벤셔널 커밋 형식의 제목과 브리핑 형식의 본문을 갖춘 준비된 PR을 엽니다. 다른 모든 플레이북의 끝에서 호출됩니다. |

</details>



호출되면 다음을 합니다.

1. 작업을 [플레이북](./skills/poteto-mode/playbooks/)에 맞추고, 그 단계를 그대로 복사한 항목들로 시작하는 할 일 목록을 엽니다.
2. 단계가 시작될 때마다 다른 스킬로 라우팅합니다.
3. 소비자와 유지보수자를 염두에 둔, 군더더기 없는(unslopped) 답변을 씁니다.

전체 규칙과 플레이북은 [`skills/poteto-mode/SKILL.md`](./skills/poteto-mode/SKILL.md)에 있습니다.

턴이 바뀌어도 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)를 계속 켜 두려면 `/` 메뉴에서 고른 뒤 엔터 대신 option+enter(Mac) 또는 alt+enter(Windows)를 누르세요. 그러면 Cursor가 에이전트 창과 CLI에서 제공하는 [커스텀 모드](https://cursor.com/docs/skills#using-a-skill-as-a-custom-mode)가 됩니다. 모드를 끝낼 때까지 매 턴 컨텍스트에 남아 있습니다. 그냥 엔터를 누르면 메시지 하나에만 붙습니다.

[`/poteto-mode`](./skills/poteto-mode/SKILL.md)는 Cursor의 `/loop` 명령과 아주 잘 어울립니다. 엄밀함을 희생하지 않고 Cursor가 몇 시간이고 일하게 만들 수 있습니다.

## 스킬

단계가 필요로 하면 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)가 이 가운데 대부분을 대신 실행합니다(`why`, `architect`, `arena`, `swarm`, `interrogate`, `unslop`, `no-comments`, `technical-writing`, `tdd`, 그리고 원칙들). 아래 표는 스킬 하나를 직접 쓰고 싶을 때를 위한 것입니다.

```
/how do we cancel runs? do we have an n+1 when we look up every run to cancel?
```

```
/interrogate review this pr.
```

<details>
<summary>모든 스킬</summary>

| 스킬 | 이럴 때 씁니다 |
|---|---|
| [`/poteto-mode`](./skills/poteto-mode/SKILL.md) | 사소하지 않은 모든 작업의 기본 진입점. |
| [`/poteto-help`](./skills/poteto-help/SKILL.md) | pstack이 처음이거나 어떤 스킬, 플레이북, 원칙이 맞는지 모를 때. 무엇을 하려는지 알아내 그 부분에 답하고, 입력할 프롬프트를 건네 줍니다. `/poteto-help`를 직접 입력할 때만 실행됩니다. |
| [`/in-your-own-words`](./skills/in-your-own-words/SKILL.md) | 에이전트가 시작하기 전에 내 목표와 문제를 되짚어 말하게 하고 싶을 때. `/in-your-own-words`를 직접 입력할 때만 실행됩니다. |
| [`/sharpen`](./skills/sharpen/SKILL.md) | 프롬프트를 보내기 전에 더 크게가 아니라 더 깊게 만들고 싶을 때: 내가 요청하지 않았지만 최고의 전문가라면 할 일, 그가 출발점으로 삼을 원자료, 그의 방법과 도구, 결과가 맞는지 확인하는 외부 검증. 다시 쓴 프롬프트를 돌려주며, 이 프롬프트는 실험으로 가릴 수 있는 선택은 에이전트에게 프로토타입으로 만들어 보게 하고 제품과 취향에 관한 선택은 나에게 남겨 둡니다. 작업 자체는 하지 않습니다. `/sharpen`을 직접 입력할 때만 실행됩니다. |
| [`/reframe`](./skills/reframe/SKILL.md) | 무엇을 만드는지 이름을 붙이지 못해서 에이전트에게 분명히 요청하지 못할 때. 내 파일과 내 말에서 출발합니다. 그것이 둘 이상의 문제를 설명할 수 있다면, 가능한 두세 가지를 각각을 구별해 주는 신호와 함께 나열하고 가장 그럴듯한 것을 고릅니다. 그런 다음 만드는 대상을 얼마나 바꿀지에 따라 순위를 매긴 전문 용어 8~12개를 줍니다. 각 용어는 내 설명 중 그것이 가리키는 부분과, 링크를 확인한 실제 프로젝트에 연결됩니다. 같은 문제를 다른 이름으로 풀어낸 이웃 분야 두세 곳에서 용어를 빌리고, 각 비유가 어디서 어긋나는지 알려 준 다음, 새 용어로 내 설명을 다시 씁니다. `/reframe`을 직접 입력할 때만 실행됩니다. |
| [`/how`](./skills/how/SKILL.md) | 하위 시스템이 어떻게 동작하는지 차근차근 설명을 듣고 싶을 때. |
| [`/why`](./skills/why/SKILL.md) | 무언가가 왜 이렇게 만들어졌는지 알고 싶을 때. 코드가 아니라 기록에서 답합니다. 그것을 도입한 커밋과 PR 토론, 이후의 변경 하나하나, 그 흔적이 빈약할 때는 다른 출처에서 답합니다. 저자들이 쓴 것을 인용하고, 자신의 추론을 표시하고, 기록으로는 답할 수 없는 것을 밝힙니다. |
| [`/recall`](./skills/recall/SKILL.md) | 작업을 시작하거나 재개할 때, 내 채팅 기록과 공유된 기록에서 어떤 주제에 대한 최근 컨텍스트를 복원해 간결한 현재 상태 브리프로 받고 싶을 때. |
| [`/ketchup`](./skills/ketchup/SKILL.md) | 내 마지막 메시지 이후 이 채팅에서 바뀐 것을 쉬운 말과 작은 그림으로 받고 싶을 때. 내 결정을 기다리는 모든 항목이 나열되고, 답장만으로 결정할 수 있게 해 줍니다. 그 때문에 답장이 길어지더라도 그렇게 합니다. |
| [`/ketchup-video`](./skills/ketchup-video/SKILL.md) | `/ketchup` 따라잡기를 자막이 달린 슬라이드 짧은 영상으로, 내 결정을 기다리는 사항은 그 아래 텍스트로 받고 싶을 때. |
| [`/blast-radius`](./skills/blast-radius/SKILL.md) | 작아 보이는 변경이 있는데, 그것이 무엇을 더 깨뜨릴 수 있는지 알고 싶을 때. 안전하다는 근거가 되는 사실 하나를 주장이 아니라 코드를 실행해서 증명합니다. |
| [`/architect`](./skills/architect/SKILL.md) | 함수 경계를 넘나드는 코드를 쓰려는 참이고, 호출자의 사용 방식, 타입, 모듈 형태를 먼저 정리하고 싶을 때. |
| [`/arena`](./skills/arena/SKILL.md) | 같은 일에 대해 N개의 시도를 병렬로 돌리고 각각에서 가장 좋은 부분을 가져오고 싶을 때. |
| [`/swarm`](./skills/swarm/SKILL.md) | 서로 다른 조각이나 경쟁에 걸쳐 N개의 워커를 병렬로 돌리고 보고서 하나로 종합하고 싶을 때. |
| [`/interrogate`](./skills/interrogate/SKILL.md) | diff가 있고, 서로 다른 모델이 그것을 깨뜨리려 시도하되 실행으로 입증된 발견만 남기고 싶을 때. |
| [`/automate-me`](./skills/automate-me/SKILL.md) | 내가 실제로 일해 온 방식에서 뽑아 만든 나만의 `-mode` 스킬을 갖고 싶을 때. |
| [`/make-bot-ui`](./skills/make-bot-ui/SKILL.md) | 버튼이 웹훅으로 Grok Bot을 깨우는 페이지나 대시보드를 원할 때. 발신자 키 전달과 Tailscale도 포함합니다. |
| [`/setup-pstack`](./skills/setup-pstack/SKILL.md) | pstack이 역할마다 쓸 모델을 고르고 싶을 때. 쓸 수 있는 모델을 감지해 설정 규칙을 기록합니다. |
| [`/reflect`](./skills/reflect/SKILL.md) | 긴 작업을 마쳤고, 그 요령을 스킬 수정으로 남기고 싶을 때. |
| [`/correct`](./skills/correct/SKILL.md) | 같은 실수로 에이전트를 계속 바로잡고 있을 때. 기록에서 실수의 종류를 찾아내고, 각각을 통하는 가장 높은 수준에서 고칩니다(아키텍처, 그다음 타입·린트·CI, 그다음 테스트, 문서는 마지막). 각 규칙과 그것을 강제하는 수단을 짝지은 표를 관리합니다. |
| [`/no-prose`](./skills/no-prose/SKILL.md) | 에이전트가 읽는 마크다운의 군더더기를 줄이고 싶을 때. 문서, 규칙, 스킬의 목록을 만들고, 강제할 수 있는 주장은 코드, 타입, 린트, 테스트로 바꾸고, 죽은 산문은 지우고, 블라인드 제거(ablation) 시험을 통과하지 못하는 남은 텍스트는 버립니다. |
| [`/teach`](./skills/teach/SKILL.md) | 변경이나 하위 시스템을 요약만 받는 것이 아니라 진짜로 이해하고 싶을 때. how와 why를 실행해 다이어그램을 하나씩 쌓아 가며 쉬운 설명 하나로 엮습니다. |
| [`/tdd`](./skills/tdd/SKILL.md) | 버그를 고치는 중이고 싼 로컬 테스트 경로가 있을 때. 실패하는 테스트를 먼저 쓰고 그다음에 고칩니다. |
| [`/benchmark-checklist`](./skills/benchmark-checklist/SKILL.md) | 벤치마크를 돌렸거나 속도 향상이나 퇴보를 측정했을 때. 수치를 보고하거나 그에 따라 행동하기 전에 점검합니다(한계 요인, 튜닝, 오류, 반복 실행, 종단 간 관련성). |
| [`/no-comments`](./skills/no-comments/SKILL.md) | 검토 전에 주석을 제거합니다. Comment Sicko를 띄우고, 수락된 발견을 고치고, 주장된 제약에는 인코딩 방법을 제안합니다. |
| [`/typescript-best-practices`](./skills/typescript-best-practices/SKILL.md) | 타입스크립트를 읽거나 고치는 중일 때. type-system-discipline 원칙을 구문으로 구체화합니다. |
| [`/figure-it-out`](./skills/figure-it-out/SKILL.md) | 맞는 기본 플레이북이 없을 때. 그 작업을 위한 엄밀하고 감사할 수 있는 플레이북을 설계합니다. |
| [`/show-me-your-work`](./skills/show-me-your-work/SKILL.md) | 검토할 수 있는 결정 기록을 원할 때. 결정을 커밋할 수 있는 tsv에 기록합니다. |
| [`/create-verification-skill`](./skills/create-verification-skill/SKILL.md) | 프로젝트에 앱 동작을 증명하는 스크립트화된 방법이 없을 때. 어떤 언어나 플랫폼에서든 기능 맵이 있는 프로젝트 로컬 검증 스킬을 생성합니다. |
| [`/maintain-verification-skill`](./skills/maintain-verification-skill/SKILL.md) | 검증 스킬의 기능 맵이 앱과 어긋났을 때. 소스 웨이브와 라이브 패스 한 번을 돌려, 입증된 수정만 담아 PR을 최대 하나 만듭니다. |
| [`/create-formal-verification-skill`](./skills/create-formal-verification-skill/SKILL.md) | 테스트가 경쟁 상태, 재시도, 상태 기계, 파서, unsafe 코드를 깨뜨리는 경우에 닿지 못할 때. 맞는 도구로 속성 하나를 검증하고, 변경할 때마다 그것을 다시 확인하는 프로젝트 로컬 스킬을 생성합니다. |
| [`/maintain-formal-verification-skill`](./skills/maintain-formal-verification-skill/SKILL.md) | 형식 검증이 다루는 코드가 마지막 확인 이후 바뀌었을 때. 모델, 하네스, 속성을 코드에 맞게 고치고 다시 실행하며, 각 실패가 검증의 어긋남(drift)인지 코드의 버그인지 알려 줍니다. |
| [`/statechart`](./skills/statechart/SKILL.md) | 동작이나 증명의 소유자가 명세를 읽는 대신 눈으로 봐야 할 때. TLA+ 모델이나 Lean 4 증명을 검사해 mermaid로 그리고, 각 규칙 위반이나 증명되지 않은 틈을 표시하고, 각각에 이르는 가장 짧은 경로를 줍니다. |
| [`/unslop`](./skills/unslop/SKILL.md) | 글을 다듬는 중일 때. AI 티를 제거합니다. |
| [`/bro`](./skills/bro/SKILL.md) | 마지막 메시지를 전문 용어 없이 평범한 사람의 말로 다시 듣고 싶을 때. |
| [`/technical-writing`](./skills/technical-writing/SKILL.md) | 문서, RFC, readme, PR 설명, 커밋 메시지를 위한 계층형 문서 표준(Diátaxis + Google 개발자 문체 + STE + Global English). |

</details>



### 예시

대개 저는 작업을 시작할 때 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)를 입력하고 플레이북으로 라우팅되게 둡니다. 나머지 스킬은 단계가 필요로 할 때 실행됩니다. 직접 꺼내 쓰는 것도 몇 가지 있습니다.


<details>
<summary>모든 예시</summary>

```
bug fix:           /poteto-mode this pr has a subtle bug where the scroll drifts every 750ms even
                   when idle. repro first, then fix and verify.
perf:              /poteto-mode a big list takes a second or two to load even though we virtualize.
                   run a cpu trace and tell me why.
feature:           /poteto-mode build a small feature behind a feature flag. verify it really works.
prototype:         /poteto-mode build two prototypes of the markdown renderer so we can compare.
                   spawn an agent for each.
multi-phase:       /poteto-mode open source these skills as a plugin. nothing internal leaks, work
                   in a temp dir, show me the dependency graph first.
overnight run:     /poteto-mode i'm going to bed. land the stack even if ci flakes. i want
                   everything merged by morning.
babysit:           /poteto-mode check on pr 123. anything outstanding?
visual parity:     /poteto-mode the row spacing is too tall when this flag is on. the second image
                   is correct. repro and fix until it matches.
figure it out:     /poteto-mode i'm stepping away. migrate every caller from the synchronous store
                   to the new async one, keeping behavior identical. i want to trust it was done
                   right when i'm back.
how:               /how do we cancel runs? do we have an n+1 when we look up every run to cancel?
why:               /why is this feature flag not on yet?
architect:         design this instrumentation to be high signal with no false positives. /architect
                   this first.
arena:             /arena take my prompt to the arena verbatim. i want to compare their proposals
                   with yours.
swarm:             /swarm check every package under packages/ against its check.sh. one worker per
                   package. one report.
interrogate:       /interrogate review this pr.
tdd:               /tdd implement
unslop:            can we unslop and tighten the new changes?
reflect:           /reflect that took too long. capture what we learned so the next run doesn't
                   repeat it.
correct:           /correct
no-prose:          /no-prose
show-me-your-work: /show-me-your-work keep a decision trail i can review when i'm back.
automate-me:       /automate-me
help:              /poteto-help which skill should i use to review this branch?
```

</details>

## `poteto-agent`와 Comment Sicko 보조 에이전트

[`/poteto-mode`](./skills/poteto-mode/SKILL.md)는 그것을 받은 채팅에서 실행됩니다. 그 채팅이 플레이북, 할 일 목록, 모든 보조 에이전트 생성을 맡습니다.

pstack은 실행 중에 생성되는 위임 작업을 위한 래퍼로 [`subagent_type: "poteto-agent"`](./agents/poteto-agent.md)도 제공합니다. 어떤 작업이든 시작하기 전에 인라인 원칙 색인을 포함해 `poteto-mode` 전체를 읽습니다. `generalPurpose`로 대체하면 이 읽기를 건너뛰어 어긋나게 됩니다. 플레이북 자체를 실행하려고 `poteto-agent`를 생성하지 마세요.

[`/poteto-mode`](./skills/poteto-mode/SKILL.md)와 [`subagent_type: "poteto-agent"`](./agents/poteto-agent.md)는 같은 래퍼를 거쳐 라우팅됩니다.

pstack은 읽기 전용 주석 검토자인 [Comment Sicko](./agents/comment-sicko.md)도 제공하며, `subagent_type: "comment-sicko"`로 쓸 수 있습니다. 보통은 직접이 아니라 [`/no-comments`](./skills/no-comments/SKILL.md)로 호출합니다.

## 원칙

스물네 개의 짧은 스킬이며 스킬마다 원칙 하나입니다. `poteto-mode`는 이를 인라인으로 색인해 두고 작업을 시작할 때 그 색인을 읽습니다. 독립된 파일은 다른 스킬이 원칙을 이름으로 참조할 수 있게 하고, 색인이 각 원칙의 전체 규칙을 가리킬 수 있게 하려고 있는 것입니다.

<details>
<summary>스물네 개의 원칙 전체</summary>

| 원칙 | 그룹 | 규칙 |
|---|---|---|
| [laziness-protocol](./skills/principle-laziness-protocol/SKILL.md) | core | 삭제와, 문제를 해결하는 가장 작은 변경 쪽으로 기웁니다. |
| [foundational-thinking](./skills/principle-foundational-thinking/SKILL.md) | core | 로직을 쓰기 전에 적용합니다: 핵심 타입과 자료 구조를 고를 때, 뼈대 작업과 기능 작업의 순서를 정할 때, 동시에 움직이는 주체들이 무엇을 공유하는지 물을 때. 자료 구조를 바르게 잡으면 뒤따르는 코드가 분명해집니다. |
| [redesign-from-first-principles](./skills/principle-redesign-from-first-principles/SKILL.md) | core | 요구 사항을 덧붙이는 대신, 처음부터 기초 가정이었던 것처럼 다시 설계합니다. |
| [attack-the-premise](./skills/principle-attack-the-premise/SKILL.md) | core | 하나의 전제를 공유하는 둘 이상의 수정이 같은 관문에서 실패했을 때 적용합니다. 그 전제를 적어 두고, 그 전제를 가정하는 수정을 또 쓰기 전에 전제를 직접 테스트합니다. |
| [subtract-before-you-add](./skills/principle-subtract-before-you-add/SKILL.md) | core | 죽은 코드, 중복된 검증기, 스텁 참조를 먼저 제거하고 더 단순해진 기반 위에 쌓습니다. |
| [minimize-reader-load](./skills/principle-minimize-reader-load/SKILL.md) | core | 질문과 답 사이의 계층 수와, 독자의 머릿속에 있는 숨은 상태를 셉니다. 호출자가 하나뿐인 래퍼는 합치고 가변 상태의 범위는 줄입니다. |
| [outcome-oriented-execution](./skills/principle-outcome-oriented-execution/SKILL.md) | core | 단계 경계가 분명한 계획된 재작성과 마이그레이션에 적용합니다. 목표 아키텍처로 수렴하고, 버리게 될 호환 코드로 매끄러운 중간 상태를 보존하지 않습니다. |
| [experience-first](./skills/principle-experience-first/SKILL.md) | core | 구현의 편의보다 사용자의 기쁨을 택합니다. 거친 기능을 많이 내기보다 다듬은 기능을 적게 냅니다. |
| [exhaust-the-design-space](./skills/principle-exhaust-the-design-space/SKILL.md) | core | 확정하기 전에 경쟁하는 프로토타입 2~3개를 만들어 나란히 비교합니다. |
| [build-the-lever](./skills/principle-build-the-lever/SKILL.md) | core | 대량 작업만이 아니라 사소하지 않은 모든 작업(편집, 마이그레이션, 분석, 검사)에 적용합니다. 손으로 하는 대신 그 일을 하거나 증명하는 도구(코드모드, 스크립트, 생성기, 또는 보조 에이전트가 따르는 스킬)를 만듭니다. 도구는 검토자가 다시 실행할 수 있는 산출물입니다. |
| [model-the-domain](./skills/principle-model-the-domain/SKILL.md) | architecture | 도메인을 흩어진 조건문이 아니라 구조로 인코딩합니다. |
| [boundary-discipline](./skills/principle-boundary-discipline/SKILL.md) | architecture | 방어 코드는 시스템 경계(CLI, 설정, 네트워크, 외부 API)에 모으고, 내부 타입은 신뢰하며, 비즈니스 로직은 순수 함수에 둡니다. |
| [type-system-discipline](./skills/principle-type-system-discipline/SKILL.md) | architecture | 불법적인 상태는 표현할 수 없게 만들고, 의미 있는 원시 값에는 브랜드를 붙이고, 외부 데이터는 경계에서 파싱하고, 변형(variant)은 빠짐없이 다루고, 권위 있는 스키마에서 파생합니다. |
| [make-operations-idempotent](./skills/principle-make-operations-idempotent/SKILL.md) | architecture | 이전에 부분적으로 실행되었더라도 같은 최종 상태로 수렴합니다. |
| [migrate-callers-then-delete-legacy-apis](./skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | architecture | 호환 계층을 보존하지 말고, 같은 웨이브에서 호출자를 마이그레이션하고 옛 API를 삭제합니다. |
| [separate-before-serializing-shared-state](./skills/principle-separate-before-serializing-shared-state/SKILL.md) | architecture | 먼저 공유 자체를 없애고, 공유된 쓰기 주체 하나가 진짜 불변식일 때만 구조적으로 직렬화합니다. |
| [prove-it-works](./skills/principle-prove-it-works/SKILL.md) | verification | 작업을 마친 뒤 완료를 선언하기 전에 적용합니다. 대리물, 자기 보고, '컴파일됩니다'가 아니라 실제 산출물(기능 실행, 실제 값 읽기, diff 검사)로 검증합니다. |
| [fix-root-causes](./skills/principle-fix-root-causes/SKILL.md) | verification | 각 증상을 시스템이 처음 잘못된 곳까지 추적해 거기서 고칩니다. 방어 코드는 그것이 다루는 상태가 정당할 때만 수정이 됩니다. |
| [sequence-verifiable-units](./skills/principle-sequence-verifiable-units/SKILL.md) | verification | 여러 단계의 작업(일괄 변경, 마이그레이션, 비슷한 편집의 연속)과 커밋과 PR을 쌓는 방식에 적용합니다. 작업을 각각 검증 가능한 상태로 끝나는 작은 단위로 나누고, 다음으로 넘어가기 전에 각각을 검사하고, 순서 자체가 검토자에게 스스로를 증명하도록 전달 순서를 정합니다. |
| [test-behavior-not-implementation](./skills/principle-test-behavior-not-implementation/SKILL.md) | verification | 테스트를 쓰거나 바꾸거나 남길 때 적용합니다. 코드의 사용자가 관찰할 수 있는 것을 단언해서, 그 동작이 깨지면 테스트가 실패하고 내부만 바뀌면 계속 통과하게 합니다. |
| [explain-the-number](./skills/principle-explain-the-number/SKILL.md) | verification | 측정한 수치(속도 향상, 퇴보, 처리량, 지연 시간, 평가 결과)를 믿거나 보고하거나 그에 따라 행동하기 전에 적용합니다. 무엇이 그것을 제한하는지 찾고, 내가 생각하는 작업이 아닌 다른 것을 측정했을 가능성을 배제합니다. |
| [guard-the-context-window](./skills/principle-guard-the-context-window/SKILL.md) | delegation | 대량의 일은 보조 에이전트에게 보내고, 메인 스레드에는 원본 페이로드가 아니라 요약을 둡니다. |
| [never-block-on-the-human](./skills/principle-never-block-on-the-human/SKILL.md) | delegation | 일단 진행하고, 결과를 보여 주고, 사람이 사후에 방향을 바로잡게 합니다. 확인은 되돌릴 수 없는 행동에만 씁니다. |
| [encode-lessons-in-structure](./skills/principle-encode-lessons-in-structure/SKILL.md) | meta | 글을 더 쓰는 대신 규칙을 린트, 메타데이터 플래그, 런타임 검사, 스크립트로 인코딩합니다. |

</details>

## 여기에 포함되지 않은 것

`poteto-mode`가 참조하지만 번들하지 않는 것이 몇 가지 있습니다.

- `/deslop`과 `deslop` 스킬은 `cursor-team-kit` 플러그인에 들어 있습니다.
- `control-cli`(CLI와 TUI용)와 `control-ui`(브라우저, Electron, 웹용)도 `cursor-team-kit`에 들어 있습니다.
- `/create-skill`은 Cursor 내장 기능입니다. Cursor에는 PR을 지켜보는 내장 `/autopilot`도 있습니다. `poteto-mode` 안에서는 PR 상태 요청이 대신 [babysit 플레이북](./skills/poteto-mode/playbooks/babysit.md)으로 갑니다.

전체 세트를 원하면 pstack과 함께 `cursor-team-kit`을 설치하세요.

## 왜 계획 스킬은 없을까요?

Cursor에는 이미 훌륭한 계획 모드가 있고 pstack과 잘 어울립니다. 하지만 저는 개인적으로 계획을 믿지 않습니다. 최고의 명세는 코드입니다. 그래도 계획을 세우고 싶다면 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)가 다루지만, 기본은 아닙니다.

## 나에게 맞게 만들기

`poteto-mode`는 제 방식입니다. 꼭 그대로 쓰고 싶지는 않을 수도 있습니다.

[`/automate-me`](./skills/automate-me/SKILL.md)를 입력하세요. 최근 기록을 살펴보고, 내가 실제로 일해 온 방식에서 `<your-name>-mode` 스킬을 초안으로 작성하며, 그 밑에서는 pstack을 거쳐 라우팅합니다. pstack을 기반으로 유지한 채 `poteto-mode`와 나란히 놓이는 나만의 라우팅 스킬을 갖게 됩니다.

모델도 설정할 수 있습니다. [`/setup-pstack`](./skills/setup-pstack/SKILL.md)을 입력하세요. 쓸 수 있는 모델을 감지해, 각 역할(코드, 판단, 검토 패널)을 모델에 대응시키는 작은 상시 적용 규칙을 기록합니다. 모든 스킬이 이 규칙을 읽으며 규칙이 없으면 합리적인 기본값으로 돌아가므로, 바꾸고 싶은 것만 재정의하면 됩니다.

기본값이 바뀌면, 바뀌기 전에 작성한 규칙은 `/setup-pstack`을 다시 실행할 때까지 옛 기본값을 계속 고정합니다. 이 실행은 인식하는 옛 기본값을 교체하고, 기본값과 모델이 다른 다른 역할은 그대로 둡니다. 인식하지 못하는 고정을 없애려면 먼저 해당 역할의 줄이나 파일을 지우세요.

## 자동화

pstack은 휴면 상태의 [benny 자동화 팩](./automations/benny/)도 제공합니다. benny는 Slack에 올라온 이슈 보고를 분류한 뒤, 확인된 버그를 재현하고 실제 UI 증거와 함께 고칩니다. 이 팩의 파일은 슬래시 스킬로 등록되지 않습니다.

설정하려면 Cursor가 [`FOR_AGENTS.md`](./automations/benny/FOR_AGENTS.md)를 가리키게 하세요. 설정은 팩을 대상 저장소의 `.cursor/automations/benny/`로 복사하고, 공유 스킬을 위해 그곳에서 pstack을 활성화하며, 사용자 설정은 복사된 팩 밖에 둡니다. benny는 Cursor automations 위에서 실행되므로 Cursor 전용입니다.

## 라이선스

MIT
