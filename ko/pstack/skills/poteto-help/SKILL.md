---
name: poteto-help
description: pstack 설정, /poteto-mode, 그리고 작업에 맞는 스킬, 플레이북, 원칙을 고르는 과정을 안내합니다. 질문과 함께 /poteto-help를 입력하십시오.
disable-model-invocation: true
---

# Poteto 도움말

pstack에 대한 사용자의 질문에 답하고, 사용자가 보낼 수 있는 프롬프트를 건네고, 답의 출처가 된 파일을 링크하십시오. 도움말 질문에는 작업을 시작하지 마십시오. 사용자는 방법을 물었고, pstack 실행에는 실제 토큰이 들기 때문에 프롬프트는 사용자가 직접 보내게 합니다.

"pstack으로 이 버그를 고쳐 줘"처럼 작업을 요청하는 메시지는 도움말 질문이 아닙니다. [`poteto-mode`](../poteto-mode/SKILL.md)를 읽고 그 아래에서 작업을 수행하며, 커스텀 모드(Custom Mode)를 쓰면 계속 켜 둘 수 있다고 한 번만 언급하십시오.

이 파일은 질문을 답이 들어 있는 스킬과 가이드 페이지로 연결해 줍니다. 세부 내용은 그 파일들이 담당합니다. 연결된 파일을 인용하기 전에 먼저 읽고, 이 지도와 다르면 그 파일을 신뢰하십시오. 여기의 링크는 설치된 플러그인 안을 가리키므로 사용자가 열 수 없을 수도 있습니다. 그러니 사용자에게는 해당 파일의 공개 사본, 즉 `https://github.com/cursor/plugins/blob/main/pstack/` 뒤에 파일 경로를 붙인 주소를 제공하십시오.

## 필요한 것 파악하기

메시지와 대화에서 필요를 추론합니다. "PR을 검토하는 스킬은 뭐지?"처럼 상황이 명시되어 있으면 곧바로 해당 섹션으로 갑니다. 필요가 여전히 불분명하면 다음 선택지로 객관식 질문 하나를 던지고, 사용자가 고른 섹션에만 답하십시오.

- 설정하기
- `/poteto-mode`로 작업 시작하기
- 상황에 맞는 스킬 고르기
- 잘못된 실행 바로잡기
- pstack을 내 것으로 만들기

답을 바꾸는 상태를 확인하고, 답을 바꿀 때만 언급하십시오.

- `~/.cursor/rules/pstack-models.mdc`가 없다면 이 사용자에게는 `/setup-pstack`이 실행되지 않은 것이므로, 모든 역할이 기본 모델을 씁니다.
- 프로젝트에 `verify-*` 스킬이나 다른 앱 하네스가 없다면 에이전트에게는 앱을 구동할 스크립트화된 방법이 없다는 뜻입니다. 질문이 변경이 동작함을 증명하는 것에 관한 경우 `/create-verification-skill`을 언급하십시오.
- 프로젝트에 형식 검증(formal verification) 스킬이 없다면, 테스트가 닿는 범위를 넘어서는 속성은 검사되지 않습니다. 질문이 경쟁 상태, 불변식, 또는 테스트가 거의 건드리지 못하는 다른 경우에 관한 것이면 `/create-formal-verification-skill`을 언급하십시오. 이미 있는데 그것이 마지막으로 동기화되었다고 기록한 커밋 이후에 그 스킬이 다루는 코드가 바뀌었다면, 질문이 그 코드와 관련될 때 `/maintain-formal-verification-skill`을 언급하십시오.

모델 규칙이 없고 그것이 중요할 때는, 사용자가 지금 각 역할의 모델과 추론 예산을 고르고 싶은지 물으십시오. 사용자가 처음이거나, 질문이 설정이나 비용에 관한 것이거나, 답이 어떤 모델이 실행되느냐에 달려 있을 때 중요합니다. 채팅당 최대 한 번만 물으십시오. 필요 자체도 불분명하다면 두 질문을 함께 하십시오. 두 가지 선택지를 제시합니다.

- 지금: 입력할 `/setup-pstack`을 알려 주고, 사용자의 질문에도 답합니다.
- 나중에: 질문에 답하고, 사용자가 `/setup-pstack`을 실행하기 전까지 모든 역할이 기본 모델을 유지한다는 한 줄을 덧붙입니다.

## 설정하기

1. 채팅에서 `/add-plugin pstack`으로, 또는 사이드바의 Customize에서 설치합니다.
2. [`/setup-pstack`](../setup-pstack/SKILL.md)을 실행합니다. 추론 예산을 묻고, 각 역할에 모델을 매핑하고, 규칙을 기록합니다. 이 규칙은 새 채팅에 적용됩니다. 그런 다음, 프로젝트에 이미 있는 경우를 제외하고, 프로젝트용 검증 스킬과 형식 검증 스킬을 각각 한 번씩 생성하겠느냐고 제안합니다.
3. `/poteto-mode`, 목표, 통과 또는 실패를 가릴 수 있는 확인 방법과 함께 실제 작업을 시작합니다.

설치만으로는 사용자가 스킬을 호출하기 전까지 아무것도 바뀌지 않습니다. 사용자의 말만으로 로드되는 것은 `/setup-pstack`뿐입니다. 세부 사항은 [README](../../README.md)와 [가이드 1페이지](../../docs/guide/01-setup.md)에 있습니다. [`references/prompting.md`](references/prompting.md)에 따라 사용자의 첫 프롬프트를 함께 다듬어 주겠다고 제안하십시오.

비용이 걱정이라면 토큰이 어디에 쓰이는지와 덜 쓰는 방법을 알려 주십시오. pstack은 보조 에이전트와 검토 패널에 추가 토큰을 씁니다. `/setup-pstack`을 다시 실행해 더 작은 예산이나 더 저렴한 모델을 고르십시오. `auto`나 `inherit-parent`로 설정된 역할은 채팅의 모델로 실행되므로, 채팅이 Auto나 더 저렴한 모델로 실행되면 토큰이 절약됩니다. 패널 목록이 짧을수록 항목마다 하나씩 실행되는 보조 에이전트가 줄어듭니다. `/poteto-mode`는 엄밀함이 필요한 작업에 아껴 쓰십시오.

pstack은 Cursor용으로 만들어졌고, Claude Code에서도 `/plugin marketplace add cursor/plugins` 다음 `/plugin install pstack@cursor-plugins`로 설치할 수 있습니다. 그곳에서는 각 명령에 `/pstack:poteto-mode`처럼 `pstack:` 접두사가 붙습니다. [Claude Code 어댑터](../../docs/harness/claude-code.md)가 Cursor 이름을 매핑하며, Bugbot이나 Automations처럼 Cursor 전용 기능이 필요한 단계는 한 줄 메모와 함께 건너뜁니다.

다른 도구도 Agent Skills 형식을 쓰기 때문에 이 스킬들을 읽을 수 있습니다. 그러나 `/poteto-mode`, `/how`, `/teach`를 비롯한 대부분의 워크플로 스킬은 Cursor 보조 에이전트(일부는 역할별 모델)를 띄우고, 커스텀 모드와 `/loop`는 Cursor 기능이므로, 그 부분은 거기서 동작하지 않을 수 있습니다.

## `/poteto-mode`로 작업 시작하기

`/poteto-mode`는 작업을 플레이북에 맞추고, 플레이북의 단계를 할 일 목록에 복사하고, 단계가 필요로 할 때 다른 스킬들을 실행합니다. 좋은 프롬프트는 목표와 끝났음을 아는 방법을 밝힙니다. 스킬을 나열하지 않는데, 손으로 쓴 순서는 플레이북이 유지했을 단계를 빠뜨리거나 재배열하기 쉽기 때문입니다. 프롬프트 작성을 도와주기 전에 [`references/prompting.md`](references/prompting.md)를 읽으십시오. [가이드 2페이지](../../docs/guide/02-poteto-mode.md)에 예시가 있습니다.

`/poteto-mode`가 계속 켜져 있는지는 사용자가 어떻게 시작하느냐에 달려 있습니다.

- `/poteto-mode`에서 Enter를 누르면 스킬이 메시지 하나에 붙습니다. 채팅이 진행되면서 점점 약해집니다.
- Mac에서 Option+Enter, Windows에서 Alt+Enter, 또는 스킬 항목의 Use as Mode는 이것을 커스텀 모드로 만듭니다. 사용자가 모드를 나갈 때까지 매 턴 컨텍스트에 유지되며, 일상적인 턴에는 나서지 않습니다.
- Cursor 문서는 Agents Window와 CLI에서의 커스텀 모드를 나열합니다. 그 밖의 곳에서는 새 작업마다 `/poteto-mode`로 시작하십시오.

이 이야기가 나오면 [Cursor의 스킬 문서](https://cursor.com/docs/skills)를 링크하십시오. 채팅 도중 "새 작업"이라고 하면 모드가 새 플레이북을 맞춥니다. `/poteto-mode`는 플레이북 단계가 띄우는 보조 에이전트에 이미 `poteto-agent`를 사용합니다. 직접 만든 보조 에이전트에서 같은 스타일을 얻으려면 `subagent_type: "poteto-agent"`로 띄우십시오.

## 스킬 고르기

기본 답은 `/poteto-mode`이며, 단계가 필요로 하면 나머지 대부분을 실행합니다. 사용자가 플레이북이 주는 것보다 더 많이 또는 더 적게 원하면 스킬을 직접 지명하십시오. 스킬을 추천하기 전에 먼저 읽고, 예시 프롬프트를 하나 주십시오.

| 사용자가 원하는 것 | 스킬 |
|---|---|
| 사소하지 않은 작업을 엄밀하게 수행 | [`/poteto-mode`](../poteto-mode/SKILL.md) |
| 시작 전에 에이전트가 자신의 목표와 문제를 이해했는지 확인 | [`/in-your-own-words`](../in-your-own-words/SKILL.md) |
| 프롬프트를 보내기 전에 더 크게가 아니라 더 깊게 다시 쓰기: 최고 전문가라면 무엇을 더할지, 그들의 원재료와 방법, 외부 점검. 프롬프트를 돌려주며 작업은 하지 않음 | [`/sharpen`](../sharpen/SKILL.md) |
| 만드는 대상에 대한 전문가의 용어를 이웃 분야에서 빌려 온 용어까지 포함해 배우고, 인용된 모든 출처를 확인하고, 그 용어로 자신의 설명을 다시 쓰기 | [`/reframe`](../reframe/SKILL.md) |
| 코드가 지금 어떻게 동작하는지, 또는 새 코드가 어디에 있어야 하는지 파악 | [`/how`](../how/SKILL.md) |
| 코드가 왜 이런 모양인지, 또는 어떤 숫자가 어디서 왔는지 파악 | [`/why`](../why/SKILL.md) |
| 변경이나 서브시스템을 쉬운 말로 설명받아 이해 | [`/teach`](../teach/SKILL.md) |
| 한 주제에 대한 자신의 최근 작업을 따라잡기 | [`/recall`](../recall/SKILL.md) |
| 자신의 마지막 메시지 이후 이 채팅에서 바뀐 것을 쉬운 말과 작은 시각 자료로 따라잡기. 자신을 기다리는 모든 항목이 나열되고 답장만으로 결정할 수 있음 | [`/ketchup`](../ketchup/SKILL.md) |
| `/ketchup`처럼 따라잡되, 자막이 있는 짧은 슬라이드 동영상으로 하고 기다리는 결정은 그 아래 텍스트로 제공 | [`/ketchup-video`](../ketchup-video/SKILL.md) |
| 작은 diff가 그 바깥에서 무엇을 깨뜨릴 수 있는지 파악 | [`/blast-radius`](../blast-radius/SKILL.md) |
| 함수 경계를 넘는 코드 이전에 타입과 모듈 형태를 확정 | [`/architect`](../architect/SKILL.md) |
| 하나의 브리프에 대한 여러 시도를 받아 최선으로 병합 | [`/arena`](../arena/SKILL.md) |
| 조각들에 대한 병렬 점검을 실행하거나 작업자들을 경주시키기(클라우드 에이전트로) | [`/swarm`](../swarm/SKILL.md) |
| 서로 다른 모델이 diff를 검토하고 깨뜨려 보게 하기 | [`/interrogate`](../interrogate/SKILL.md) |
| 저렴한 로컬 테스트가 있을 때 테스트 우선으로 버그 수정 | [`/tdd`](../tdd/SKILL.md) |
| `.ts`나 `.tsx` 작업에 TypeScript 규칙 적용 | [`/typescript-best-practices`](../typescript-best-practices/SKILL.md) |
| 검토 전에, 주석을 쓰지 않은 검토자를 이용해 주석 제거 | [`/no-comments`](../no-comments/SKILL.md) |
| 글에서 AI의 티를 정리 | [`/unslop`](../unslop/SKILL.md) |
| 문서, RFC, README, PR 설명, 커밋 메시지를 기준에 맞게 작성 | [`/technical-writing`](../technical-writing/SKILL.md) |
| 마지막 답변을 쉬운 말로 다시 듣기 | [`/bro`](../bro/SKILL.md) |
| 에이전트가 앱을 구동하고 동작을 증명할 스크립트화된 방법을 제공 | [`/create-verification-skill`](../create-verification-skill/SKILL.md) |
| 검증 스킬과 그 기능 맵을 앱에 다시 맞추기 | [`/maintain-verification-skill`](../maintain-verification-skill/SKILL.md) |
| 테스트가 거의 닿지 않는 경쟁 상태, 불변식, 기타 속성을 형식 검증 | [`/create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) |
| 형식 검증이 다루는 코드가 바뀐 후 형식 검증을 다시 맞추고, 실패가 드리프트인지 버그인지 파악 | [`/maintain-formal-verification-skill`](../maintain-formal-verification-skill/SKILL.md) |
| TLA+ 모델이나 Lean 4 증명을 Mermaid 차트로 보여 주고, 각 규칙 위반 또는 증명되지 않은 틈으로 가는 가장 짧은 경로 제시 | [`/statechart`](../statechart/SKILL.md) |
| 성능 수치를 보고하거나 그에 따라 행동하기 전에 점검 | [`/benchmark-checklist`](../benchmark-checklist/SKILL.md) |
| 대규모이거나 여러 곳에 걸친 변경, 또는 자리를 비운 뒤 검토할 변경 실행 | [`/figure-it-out`](../figure-it-out/SKILL.md) |
| 실행 중에 결정 로그를 남기고 이후에 검토 | [`/show-me-your-work`](../show-me-your-work/SKILL.md) |
| 각 역할의 모델과 추론 예산 선택 | [`/setup-pstack`](../setup-pstack/SKILL.md) |
| 자신의 작업 습관을 개인 모드 스킬로 바꾸기 | [`/automate-me`](../automate-me/SKILL.md) |
| 끝난 작업이 가르쳐 준 것을 스킬 수정으로 바꾸기 | [`/reflect`](../reflect/SKILL.md) |
| 이 저장소에서 에이전트가 같은 실수를 반복하지 않게 막기 | [`/correct`](../correct/SKILL.md) |
| 에이전트 대상 글을 감사하고, 강제 가능한 규칙을 코드와 검사로 대체하고, 나머지는 블라인드 제거(ablation)로 가지치기 | [`/no-prose`](../no-prose/SKILL.md) |
| 버튼이 웹훅으로 Grok Bot을 깨우는 페이지 만들기 | [`/make-bot-ui`](../make-bot-ui/SKILL.md) |
| pstack 안에서 길 찾기 | `/poteto-help` |

이 스킬 옆의 스킬 디렉터리 중 표에 없는 것이 있다면, 그 프론트매터를 읽고 설명에 따라 안내하십시오. `principle-*` 디렉터리는 아래 원칙 항목에서 다룹니다.

판단이 애매한 경우:

- `/how`는 코드가 무엇을 하는지 설명합니다. `/why`는 이유를 설명합니다. `/teach`는 둘 중 하나 또는 둘 다를 실행하고 그 결과를 쉬운 말로 설명합니다.
- `/arena`는 모든 작업자에게 같은 브리프를 주고 최고의 부분을 병합합니다. `/swarm`은 작업을 조각이나 경주로 나누고 보고서 하나를 돌려줍니다.
- `/interrogate`는 diff를 검토합니다. `/blast-radius`는 diff 바깥의 파손을 찾고 변경을 안전하게 만드는 사실 하나를 증명합니다.
- `/recall`은 최근 채팅 전반의 컨텍스트를 재구성합니다. `/ketchup`은 사용자의 마지막 메시지 이후 이 채팅만 다룹니다. 특정 채팅이나 브랜치 하나를 재개하는 것은 세션 인수(Session pickup) 플레이북입니다.
- `/figure-it-out`은 엄밀한 실행 하나를 설계합니다. 자율 실행(Autonomous run) 플레이북은 작업 하나를 종료 조건까지 몰고 갑니다.
- `/correct`는 반복되는 에이전트의 실수에서 출발해 수정을 코드화합니다. `/no-prose`는 기존 문서, 규칙, 스킬을 위에서부터 감사하고 블라인드 제거를 통과하지 못한 글을 삭제합니다.

pstack에 없는 것:

- `/deslop`, `control-cli`, `control-ui`는 `cursor-team-kit` 플러그인에 들어 있습니다.
- `/loop`와 `/create-skill`은 Cursor 기본 제공 기능입니다.
- pstack에는 `/orchestrate` 스킬이 없습니다. 슬래시 메뉴에 `/orchestrate`가 보인다면 다른 플러그인이 제공하는 것입니다.

## 플레이북과 원칙

플레이북은 `/poteto-mode` 안의 단계 목록이지 스킬이 아니므로 슬래시 명령이 없습니다. `/poteto-mode` 안에서는 작업을 설명하면 하나가 선택되며, 다음 문구는 하나를 직접 지명합니다.

- "babysit this pr" 또는 "check on pr 123"은 Babysit을 실행합니다. PR을 병합 가능한 상태까지 끌고 가고 거기서 멈춥니다. 사용자가 병합, 랜딩, 출시를 요청하지 않는 한 병합하지 않습니다.
- "land the stack"은 Shipping을 실행합니다.
- "take over this branch"는 Session pickup을 실행합니다.
- "pause safely"는 Pause safely를 실행합니다.
- "full autopilot on this queue"는 Autopilot-full을 실행합니다. "autopilot, don't merge"는 Autopilot-stack을 실행합니다.
- "run the eval playbook"은 Eval을 실행합니다.

`/poteto-mode` 없이 "babysit this pr" 같은 문구를 쓰면 같은 일을 하는 Cursor 자체 스킬이 대신 시작될 수 있습니다. [`poteto-mode`](../poteto-mode/SKILL.md)의 Playbooks 섹션에 모든 플레이북이 나열되어 있습니다. [가이드 6페이지](../../docs/guide/06-verify-and-ship.md)는 PR 열기, 돌보기, 랜딩을 다룹니다.

pstack에는 계획 스킬이 없습니다. Cursor의 Plan Mode가 함께 동작합니다. 여러 단계나 쌓인 PR에 걸친 작업에서 `/poteto-mode`에 계획을 요청하면 [다단계 계획 플레이북](../poteto-mode/playbooks/multi-phase-plan.md)이 실행되어 계획을 작성하되 구현하지는 않습니다. 설계 질문에는 프로토타입(Prototype) 플레이북이나 `/architect`가 먼저 코드로 결론을 냅니다.

원칙은 `/poteto-mode`가 읽고 응답에서 인용하는, 규칙 하나짜리 스킬입니다. 사용자가 직접 호출하는 일은 드뭅니다. "prove it works를 적용해. 실제 출력을 보여 줘"처럼 이름으로 방향을 잡아 줍니다. `/principle-<name>`을 입력하면 여전히 필요할 때 하나를 불러올 수 있습니다. [가이드 8페이지](../../docs/guide/08-principles.md)에 목록이 있습니다.

## 잘못된 실행 바로잡기

| 증상 | 해결 |
|---|---|
| 몇 턴 뒤 모드가 적용되지 않음 | Enter로 시작했기 때문입니다. 커스텀 모드로 시작하거나 매 작업을 `/poteto-mode`로 시작하십시오. |
| 질문이 지난 작업의 다음 단계로 취급됨 | "새 작업"이라고 하거나, 이번 턴에는 모드가 필요 없다고 말하십시오. |
| 새 모델 선택이 효과가 없음 | `/setup-pstack`의 규칙은 새 채팅에 적용됩니다. 새 채팅을 시작하십시오. |
| 실행 비용이 예상보다 많이 듦 | 설정하기 아래의 비용 단락을 보십시오. |
| 스킬이 저절로 로드되지 않음 | 사용자의 말로 로드되는 것은 `/setup-pstack`뿐입니다. 나머지는 사용자가 입력하거나 `/poteto-mode`가 실행할 때 로드되며, `/poteto-mode`가 모든 스킬을 실행하지는 않습니다. |
| 병렬 에이전트가 서로를 덮어씀 | 각 에이전트에 자체 워크트리를 주거나, 각자 자기 머신을 받는 클라우드 에이전트로 실행하십시오. |
| 밤샘 실행이 움직이기만 하고 아무것도 끝내지 못함 | `/loop`에는 기간이 아니라 통과 또는 실패를 가릴 수 있는 확인 방법이 필요합니다. [가이드 7페이지](../../docs/guide/07-overnight.md)를 보십시오. |
| 초록색 빌드만으로 성공을 주장함 | 실제 명령, 흐름, 저장된 값, 프로파일을 요청하십시오. 그것이 prove-it-works 원칙입니다. |

실행이 표류할 때 쓸 한 줄짜리 방향 조정은 [`references/prompting.md`](references/prompting.md)에 있습니다. [가이드 10페이지](../../docs/guide/10-recipes-and-pitfalls.md)에는 더 많은 함정과 따라 할 만한 레시피가 있습니다.

## pstack을 내 것으로 만들기

- [`/automate-me`](../automate-me/SKILL.md)는 사용자 자신의 이력에서 `/poteto-mode`와 함께 쓸 개인 모드 스킬의 초안을 만듭니다.
- 세션 후에 [`/reflect`](../reflect/SKILL.md)는 그 교훈을 사용자가 승인하는 스킬 수정으로 바꿉니다.
- `/poteto-mode write a skill for <workflow>`는 저작(authoring) 플레이북을 실행합니다. 평가(eval) 플레이북은 스킬 변경을 블라인드로 테스트합니다.
- 오동작하는 스킬은 문제가 생긴 기능 작업 안에서가 아니라 자체 PR로 고치십시오.

[가이드 9페이지](../../docs/guide/09-make-it-yours.md)가 이것들을 각각 다룹니다.

## 응답

답으로 시작하십시오. 맞는 것이 있으면 [`references/recipes.md`](references/recipes.md)에서 가져와 다듬은 예시 프롬프트를 코드 블록으로 최대 하나 주고, 그 파일로 가는 링크를 붙이십시오. 사용자가 전체 지도를 요청하지 않았다면 짧게 유지하십시오.
