# 코드를 쓰기 전에 설계하기

어려운 설계를 한 번만 시도하면 모델이 처음 떠올린 형태에 갇힙니다. `/architect`는 구현 전에 타입과 경계를 정리합니다. `/arena`는 같은 요청서로 여러 번 시도하게 하고 가장 좋은 부분을 합칩니다. `/interrogate`는 다른 모델들이 결과물을 깨 보려고 시도하게 합니다. 설계 종합이 아니라 범위 확보(coverage)가 목적일 때는 `/swarm`이 조각이나 경주(race)를 나눠 맡기고 결과를 취합합니다.

가장 흔한 설계 실수 두 가지는 에이전트의 첫 설계를 그대로 받아들이는 것과, 어떤 코드로도 검증되지 않은 계획을 다듬는 것입니다. 이 페이지는 두 가지를 모두 바로잡습니다. 계획은 코드로 세웁니다. 프로토타입이 열린 질문에 답하고, README나 튜토리얼이 목표를 정하고, 글로 쓴 계획은 마지막에 나옵니다.

![세 로봇이 /architect, /arena, /interrogate 패널 아래 각자의 책상에서 경쟁하는 다리 모형을 설계하고, 클립보드를 든 심사 로봇이 회의적인 눈으로 살펴보고 있다.](./images/design.jpg)

## `/architect`로 형태 정하기

```text
/architect design the import pipeline before writing any code. i care most about how callers use it.
```

[`/architect`](../../skills/architect/SKILL.md)는 먼저 변경이 건드리는 모든 시스템을 추적합니다. 그다음 타입, 시그니처, 모듈 경계를 갖춘 서로 다른 두 가지 형태를 스케치하고, 상태마다 소유자가 하나이고 작업마다 방법이 하나이며 호출자가 알아야 할 것이 가장 적은 쪽을 고릅니다. 크거나 논쟁이 되는 설계라면 혼자 스케치하는 대신 `/arena`를 실행합니다. 코드 이전에 설계를 보고 싶다면 프롬프트에 그렇게 적으세요.

코드를 쓰기 시작했다고 해서 설계가 신성불가침은 아닙니다. 같은 임시방편이 계속 되돌아오면 `/architect`는 땜질하지 않고 다시 설계합니다.

## `/arena`로 시도를 여러 갈래로 펼치기

```text
/arena take my prompt to the arena verbatim. i want to compare their proposals with yours.
```

[`/arena`](../../skills/arena/SKILL.md)는 그 밑바탕이 되는 범용 도구입니다. 보조 에이전트 N개가 같은 설계 또는 코드 요청서를 병렬로 시도하며, 각자 자기 워크트리나 디렉터리에 씁니다. 다른 모델 벤더의 읽기 전용 심사자가 기준표에 따라 모든 후보에 점수를 매깁니다. 다른 벤더의 모델을 실행할 수 없으면 조정자가 심사자를 건너뛰고 직접 기반을 고릅니다. 조정자는 각 후보를 처음부터 끝까지 읽고, 기반을 고르고, 탈락한 후보에서 가장 좋은 아이디어를 접붙인 뒤 결과를 검증합니다.

```mermaid
flowchart LR
    A[One task] --> B[Configured panel]
    B --> C[Candidate 1]
    B --> D[Candidate 2]
    B --> E[Candidate N]
    C --> F[Cross-judge]
    D --> F
    E --> F
    F --> G[Pick a base]
    G --> H[Graft the best parts]
    H --> I[Verify]
```

패널은 [`/setup-pstack`](../../skills/setup-pstack/SKILL.md) 설정에서 가져오며, 작업별로 조정할 수 있습니다. 결정이 중요하면 후보를 늘리고, 그렇지 않으면 줄이세요.

```text
/arena this, 5 candidates. the cache key format is expensive to change later.
```

## `/swarm`으로 조각과 경주 맡기기

```text
/swarm check every package under packages/ against its check.sh. one worker per package. one report.
```

[`/swarm`](../../skills/swarm/SKILL.md)은 독립된 조각, 커버리지 매트릭스, 시련(gauntlet) 레인, 탐색 분할, 선언된 경주 갈래에 작업자 N명을 펼칩니다. 각 작업자는 자기 범위와 검사를 받아 `PASS`, `ISSUES`, `BLOCKED` 중 하나로 보고합니다. 부모는 작업자들을 기다린 뒤 빈틈이나 이탈이 있으면 그것을 담아 간결한 보고서 하나로 돌려줍니다.

병렬성이 범위를 넓혀 주거나 독립된 검사를 경주시킬 때 쓰세요. `/arena`는 모든 작업자에게 같은 설계 또는 코드 요청서를 주고 기반을 골라 가장 좋은 부분을 접붙입니다. `/swarm`은 조각을 맡기거나, 미리 선언한 선택 규칙으로 경주를 돌립니다. 기반 선택과 접붙이기 절차는 쓰지 않습니다.

## `/interrogate`로 깨뜨려 보기

```text
/interrogate the whole branch, but skeptically. no nitpicks unless it's an actual bug or regression.
```

[`/interrogate`](../../skills/interrogate/SKILL.md)는 변경 사항과 그 의도를 설정된 모델의 적대자들에게 주고, 각 적대자는 실제 코드를 실행해 그것을 깨뜨리려 합니다. 적대자마다 찾아내는 실패가 다릅니다. 지적 사항은 그 명령을 다시 실행했을 때 의도를 깨는 실패가 나타날 때만 살아남습니다. 보고서에는 검증된 지적 사항 전부와 그것을 찾아낸 적대자들, 그리고 각 적대자가 버린 항목과 그 이유가 나오며, 아무것도 적용하지 않습니다.

버려진(Dropped) 목록도 읽어 보세요. 판정을 뒤집을 수 있습니다.

## 토론하지 말고 프로토타입을 만들기

첫 번째 설계를 그대로 받아들이지 마세요. 몇 가지를 요청하고, 눈으로 볼 수 있는 증거로 고르세요.

```text
/poteto-mode prototype a few options for the new dropdown menu. take screenshots or videos for me to compare.
```

[프로토타입 플레이북](../../skills/poteto-mode/playbooks/prototype.md)은 임시 디렉터리에 버리기용 스케치를 만들고, 변형들을 하나의 전환기 뒤에 두고, 각각을 실행하며 스크린샷이나 소요 시간을 기록합니다. UI뿐 아니라 동작과 알고리즘에도 쓸 수 있습니다. 프로토타입은 코드로 하는 계획입니다. 에이전트가 사용자에게 묻는 대신 무언가를 실행해서 스스로 열린 질문에 답하게 하고, 사용자가 생각하지 못했을 선택지가 나올 여지도 남깁니다.

같은 아이디어를 실제 설계로 확장할 수 있습니다. `/architect`를 프로토타입과 짝지어 쓰고 검토 관문을 유지하세요.

```text
/poteto-mode we need rate limiting for external webhooks. /architect it first, and answer open questions with prototypes. let me review before proceeding.
```

추상적인 계획에 적대자를 쓰지 마세요. `/interrogate`는 실행으로 입증되지 않은 지적 사항을 모두 버리므로, 뒷받침하는 코드가 없는 계획은 깨뜨릴 것이 거의 없습니다. 프로토타입으로 질문을 해결한 뒤, 만들어진 결과물을 검토하세요.

## 공유 코드는 README부터 쓰기

다른 코드가 사용할 패키지나 API라면, 사용자가 읽을 문서부터 시작하세요.

```text
/poteto-mode write a tutorial for how i would use the new config package first. then /teach me why it beats the current one.
```

튜토리얼을 먼저 쓰면 호출자의 관점을 취할 수밖에 없습니다. 가상의 사용자에게 API를 설명하고, 거기서 거꾸로 구현으로 내려갑니다. 이 문서는 에이전트가 자기 작업을 대조해 볼 구체적인 목표가 되기도 합니다. 문서 자체가 중요할 때는 [`/technical-writing`](../../skills/technical-writing/SKILL.md)을 지정하세요. 그러면 튜토리얼이 튜토리얼로 남고, 참조 문서와 설명이 한꺼번에 뒤섞이지 않습니다.

## 설계가 정해진 뒤에 계획하기

pstack에는 계획 스킬이 의도적으로 없습니다. 글로 쓴 계획이 필요하다면 설계가 정해진 뒤에 요청하세요.

```text
/poteto-mode turn this design into a plan. small verifiable PRs, each with its own verification steps.
```

[다단계 계획 플레이북](../../skills/poteto-mode/playbooks/multi-phase-plan.md)은 남은 열린 질문을 프로토타입으로 해결한 다음, PR마다 한 섹션씩 쓰고 각 섹션은 변경이 동작한다는 증명으로 끝맺습니다. 테스트 스위트가 통과한다는 것만으로는 그 증명이 되지 않습니다. 계획이 산출물입니다. 플레이북은 계획을 구현하지 않으며, 실행은 사용자가 시작하라고 말할 때만 시작됩니다.

마이그레이션이라면 프롬프트에 기준을 밝히세요.

```text
/poteto-mode plan the migration of our ui library to the new styling system. small verifiable PRs, each with visual regression checks. the result must match the original exactly, bugs included.
```

"bugs included"는 마이그레이션이 가는 길에 슬쩍 무언가를 고쳐서 옛 결과와 새 결과를 비교할 수 없게 되는 일을 막아 줍니다. 며칠에 걸치는 프로젝트라면 다른 에이전트가 진행 중인 작업을 볼 수 있도록 한동안 계획을 저장소에 커밋해 둘 수 있습니다. 작업이 반영되면 지우세요.

## 작업에는 설계 작업이 얼마나 필요한가?

모든 변경에 이것이 필요한지 궁금할 수 있습니다. 아닙니다. 대부분의 변경에는 이 중 아무것도 필요하지 않습니다. 대략적인 사다리는 다음과 같습니다.

- 끝난 작은 변경이 미덥지 않다면 `/interrogate`만으로 충분합니다.
- 함수 경계를 넘나들거나 소유권을 옮기는 변경에는 `/architect`가 어울리며, 설계가 크거나 논쟁이 되면 `/arena`가 함께 따라옵니다.
- 이름, 형식, 알고리즘처럼 독립된 시도가 도움이 되는 독립적인 결정은 `/arena`를 직접 씁니다.
- 커버리지 매트릭스, 병렬 검사 묶음, 갈래가 선언된 경주는 `/swarm`입니다.
- 레이아웃, 소요 시간, 접근 방식처럼 무언가를 실행해서 답할 수 있는 열린 질문에는 토론 대신 프로토타입을 만듭니다.
- 되돌리는 데 비용이 큰 논쟁적인 설계는 `/architect`를 쓰고, 출시 전에 `/interrogate`를 씁니다.
- 여러 PR에 걸치는 작업은 설계가 정해진 뒤에 쓴 계획을 갖춥니다.

`/poteto-mode`는 이미 이 사다리를 적용합니다. 경계를 넘나드는 작업은 `/architect`를 자동으로 발동하므로, 기본값보다 더 많이 또는 더 적게 살펴보고 싶을 때 주로 이 스킬들을 직접 부르게 됩니다.

다음: [변경 구축하고 정리하기](./05-build-and-clean.md).
