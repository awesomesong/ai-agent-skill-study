# 바꾸기 전에 코드를 이해하기

이해하지 못하는 코드를 고치면 미묘한 회귀(regression)가 출시되고, 이는 에이전트에게도 여러분에게도 마찬가지입니다. 에이전트는 보통 둘 중 한 가지로 실패합니다. 여러분이 원하는 것을 잘못 읽거나, 일을 제대로 할 컨텍스트가 없는 경우입니다. 첫 번째는 [프롬프트에 넣을 내용](./02-poteto-mode.md#what-goes-in-a-prompt)에서 다룹니다. 이 페이지는 두 번째를 다룹니다.

pstack은 네 가지 진입로를 제공합니다. `/how`는 코드가 지금 무엇을 하는지 설명합니다. `/why`는 코드가 그런 모양이 된 이유를 파헤칩니다. `/teach`는 둘을 하나의 설명으로 엮습니다. `/recall`은 어떤 주제에 대한 여러분 자신의 최근 컨텍스트를 다시 구성합니다. 어느 것이든 에이전트가 직접 확인할 수 있는 말로 스스로를 설명하게 만듭니다. 여러분보다 코드를 더 잘 아는 에이전트를 감독하는 방법이 바로 이것입니다.

![탐정이 돋보기로 기계 설계도를 살펴보고 로봇들이 사건 파일을 가져오는 모습. 뒤쪽 증거 보드는 /how와 /why 아래의 단서들을 연결하고 있다.](./images/understanding.jpg)

## 읽기 전용 조사로 시작하기

원인이 분명하지 않을 때는 수정이 아니라 조사 결과를 요청하세요.

```text
/poteto-mode investigate why background jobs time out every few hours. give me what we know, what data you used, and your best hypotheses. don't change any code yet.
```

"don't change any code yet"는 이 요청을 [조사 플레이북](../../skills/poteto-mode/playbooks/investigation.md)으로 보냅니다. 플레이북은 코드를 추적하고, 동기에 관한 질문에는 `/why`를 더하며, 출처를 밝힌 설명을 돌려줍니다. 여러 선택지 중에서 골라야 할 때는 트레이드오프 표가 붙은 추천안을 돌려줍니다. "what data you used"를 물으면 에이전트가 증거와 추측을 구분하게 됩니다. 조사 결과가 수정 방향을 가리키면, 수정은 새 작업으로 시작하세요.

## `/how`로 동작 추적하기

```text
/how do we dedupe notifications? is there an n+1 when we look up subscribers?
```

실제로 궁금한 질문을 그대로 하세요. [`/how`](../../skills/how/SKILL.md)는 코드를 읽고, 그 서브시스템을 소개해 주는 시니어 엔지니어 수준으로 런타임 흐름, 핵심 타입, 직관적이지 않은 부분을 답합니다. 코드를 탐색하고 설명을 쓰는 읽기 전용 보조 에이전트를 하나 시작합니다.

## `/why`로 이력 파헤치기

```text
/why was the retry limit set to five? does the reason still hold?
```

[`/why`](../../skills/why/SKILL.md)는 코드가 아니라 기록을 바탕으로 답합니다. 해당 코드를 도입한 커밋과 PR 논의, 그리고 이후의 각 변경을 읽고, 그 흔적이 빈약하면 다른 출처도 살펴봅니다. 답변은 작성자들이 쓴 내용을 인용하고, 에이전트 자신의 추론은 추론이라고 표시하며, 기록이 답해 주지 못하는 부분을 밝힙니다. "아무도 이유를 적어 두지 않았다"도 그 자체로 하나의 답이기 때문입니다.

두 명령은 자연스럽게 함께 쓸 수 있습니다. 엉망이 된 이유를 이력이 설명해 줄 것 같다면 `do why first then how`가 좋은 프롬프트입니다.

## `/teach`로 제대로 이해하기

```text
/teach me how this PR changes retries. convince me it fixes the cause and not the symptom.
```

[`/teach`](../../skills/teach/SKILL.md)는 요약만으로는 부족할 때 씁니다. `/how`와 `/why`(작은 변경이라면 둘 중 하나만)를 실행하고, 그 결과를 도해를 하나씩 쌓아 가는 쉬운 설명으로 엮습니다. "convince me"라는 표현은 재사용할 가치가 있습니다. 설명을 한 바퀴 둘러보는 투어가 아니라 시험해 볼 수 있는 논증으로 바꿔 주기 때문입니다.

에이전트 자신의 선택에도 쓸 수 있습니다.

```text
/teach me why you implemented it this way and not with a queue. what did you trade off, and why?
```

가르치는 일은 여러분만큼이나 에이전트에게도 도움이 됩니다. 자기 작업을 설명해야 하는 에이전트는 자신 있게 말하고 넘어가는 대신, 코드를 읽고 모든 주장에 증거를 대야 합니다.

## `/recall`로 자신의 컨텍스트 복원하기

```text
/recall catch me up on the export work from last week
```

[`/recall`](../../skills/recall/SKILL.md)은 여러분 자신의 최근 채팅과 공유 기록(이슈, 이전 수정, 아직 발생하는 오류)을 훑어서, 현재 상황과 다음 할 일을 요약한 브리프를 돌려줍니다. 지난 채팅에는 새 에이전트에게 없는 컨텍스트가 있으므로, 오래된 주제의 새 작업은 먼저 그 컨텍스트를 불러온 다음 새 입력을 넘기면서 시작하세요.

```text
/recall my work on the virtualized list from yesterday, then read this bug report.
```

특정 채팅 하나를 이어서 하고 싶다면 `/recall`이 아니라 아래의 세션 인수 플레이북을 쓰세요.

## 세션 인수로 이전 작업 넘겨받기

다른 에이전트(또는 지난주의 여러분)가 브랜치를 작업 도중에 남겨 두었을 때는 이렇게 합니다.

```text
/poteto-mode take over this branch. read the decision log, figure out what's done, and continue from there. don't redo finished work.
```

[세션 인수 플레이북](../../skills/poteto-mode/playbooks/session-pickup.md)은 이전의 흔적을 권위 있는 기록으로 취급합니다. 브랜치의 상태와 결정을 복원하고, 재개 지점을 짚고, 물려받은 주장은 처음부터 다시 도출하지 않고 원래 목표에 비추어 검증합니다.

**함정:** "어차피 에이전트가 코드를 읽을 테니"라며 이 페이지의 스킬을 건너뛰지 마세요. 추적된 모델 없이 수정부터 시작하는 에이전트는 그럴듯해 보이는 첫 번째 지점에서 증상을 고치기 쉽습니다. `/how`를 먼저 하는 편이 두 번째 버그보다 쌉니다.

다음: [변경 설계하기](./04-design.md).
