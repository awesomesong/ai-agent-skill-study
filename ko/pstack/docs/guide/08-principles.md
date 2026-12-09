# 원칙 이름으로 조종하기

pstack은 24개의 원칙을 각각 별도의 스킬로 제공합니다. `/poteto-mode`는 여러 단계로 이루어진 모든 작업을 시작할 때 원칙 색인을 읽고, 작업이 해당되는 원칙을 적용하며, 답변에서 적용한 원칙의 이름과 그 원칙이 바꾼 결정을 함께 밝힙니다.

원칙은 직접 호출하지 않습니다. 이름을 이용해 조종합니다. 각 이름은 에이전트가 이미 읽은 완결된 규칙을 가리키므로, 한마디로 몇 문단의 지시보다 더 정확하게 작업의 방향을 바꿀 수 있습니다.

## 실제로 조종하는 모습

에이전트가 기존 어댑터 세 개 위에 새 어댑터를 덧붙이려 한다고 해 봅시다.

```text
use subtract before you add. delete the obsolete adapters first, then design what's left.
```

빌드가 통과했다는 이유로 성공을 주장한다고 해 봅시다.

```text
apply prove it works. run the real import flow and show me the written records.
```

병렬로 진행하던 두 시도가 같은 브랜치에 쓰려고 한다고 해 봅시다.

```text
separate before serializing shared state. give each attempt its own worktree, no locks.
```

각 문구가 효과가 있는 것은 그 뒤의 규칙이 구체적이기 때문입니다. 그래도 에이전트는 답변에서 그 규칙이 어떤 결정을 바꿨는지 말해야 합니다. 결정이 따라오지 않는 원칙 인용은 에이전트가 규칙의 이름만 대고 적용하지는 않았다는 뜻입니다.

## 24개 원칙 간단히 보기

핵심 원칙은 얼마나 만들지, 언제 설계를 다시 생각할지를 결정합니다.

- [게으름 규약(Laziness Protocol)](../../skills/principle-laziness-protocol/SKILL.md)은 삭제와, 문제를 해결하는 가장 작은 변경을 선호합니다.
- [기초적 사고(Foundational Thinking)](../../skills/principle-foundational-thinking/SKILL.md)는 로직을 쓰기 전에 핵심 데이터 구조부터 고릅니다.
- [제1원리에서 다시 설계하기(Redesign from First Principles)](../../skills/principle-redesign-from-first-principles/SKILL.md)는 새 요구 사항을 처음부터 있었던 것처럼 통합합니다.
- [전제를 공격하라(Attack the Premise)](../../skills/principle-attack-the-premise/SKILL.md)는 두 번 이상 실패한 수정이 공유한 전제를 적어 두고, 다음 수정에 앞서 그것을 직접 테스트합니다.
- [더하기 전에 빼라(Subtract Before You Add)](../../skills/principle-subtract-before-you-add/SKILL.md)는 그 위에 쌓기 전에 죽은 짐을 걷어 냅니다.
- [독자의 부담을 최소화하라(Minimize Reader Load)](../../skills/principle-minimize-reader-load/SKILL.md)는 독자가 머릿속에 담고 있어야 하는 계층과 숨은 상태를 줄입니다.
- [결과 지향 실행(Outcome-Oriented Execution)](../../skills/principle-outcome-oriented-execution/SKILL.md)은 버릴 호환 상태를 보존하는 대신 재작성이 목표 설계로 수렴하게 합니다.
- [경험 우선(Experience First)](../../skills/principle-experience-first/SKILL.md)은 구현의 편의보다 사용자가 얻는 결과를 택합니다.
- [설계 공간을 남김없이 탐색하라(Exhaust the Design Space)](../../skills/principle-exhaust-the-design-space/SKILL.md)는 선례가 없을 때 서로 경쟁하는 프로토타입을 두세 개 만듭니다.
- [지렛대를 만들어라(Build the Lever)](../../skills/principle-build-the-lever/SKILL.md)는 작업을 수행하거나 증명하는 스크립트를 만들어 검토자가 다시 실행할 수 있게 합니다. 에이전트가 같은 일을 계속 손으로 하고 있다면, 자신에게 있었으면 하는 도구나 스킬을 직접 쓰게 하세요. 스크립트가 매번 같은 방식으로 한 단계를 처리할 수 있다면 스크립트를 쓰고, 에이전트는 판단이 필요한 일에 쓰세요.

아키텍처 원칙은 상태, 검증, 호환성이 어디에 있어야 하는지를 결정합니다.

- [도메인을 모델링하라(Model the Domain)](../../skills/principle-model-the-domain/SKILL.md)는 반복되는 규칙을 흩어진 조건문이 아니라 하나의 구조에 담습니다.
- [경계 규율(Boundary Discipline)](../../skills/principle-boundary-discipline/SKILL.md)은 경계에서 검증하고 내부 타입은 신뢰합니다.
- [타입 시스템 규율(Type System Discipline)](../../skills/principle-type-system-discipline/SKILL.md)은 불가능한 상태를 표현할 수 없게 만듭니다.
- [연산을 멱등하게 만들어라(Make Operations Idempotent)](../../skills/principle-make-operations-idempotent/SKILL.md)는 재시도가 같은 최종 상태로 수렴하게 합니다.
- [호출자를 옮긴 다음 레거시 API를 삭제하라(Migrate Callers Then Delete Legacy APIs)](../../skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md)는 마이그레이션과 삭제를 한 번에 처리합니다.
- [공유 상태를 직렬화하기 전에 분리하라(Separate Before Serializing Shared State)](../../skills/principle-separate-before-serializing-shared-state/SKILL.md)는 조율을 추가하기 전에 공유 자체를 없앱니다.

검증 원칙은 무엇이 증거로 인정되는지를 정의합니다.

- [작동함을 증명하라(Prove It Works)](../../skills/principle-prove-it-works/SKILL.md)는 대용물이 아니라 실제 산출물을 검증합니다.
- [근본 원인을 고쳐라(Fix Root Causes)](../../skills/principle-fix-root-causes/SKILL.md)는 코드를 바꾸기 전에 재현하고 원인까지 추적합니다.
- [작업을 검증 가능한 단위로 나열하라(Sequence Work into Verifiable Units)](../../skills/principle-sequence-verifiable-units/SKILL.md)는 작은 단위마다 다음 단위를 시작하기 전에 확인으로 끝냅니다.
- [구현이 아니라 동작을 테스트하라(Test Behavior, Not Implementation)](../../skills/principle-test-behavior-not-implementation/SKILL.md)는 코드 사용자가 관찰할 수 있는 것을 단언하므로, 그 동작이 깨지면 테스트가 실패하고 내부가 바뀌어도 테스트는 살아남습니다.
- [숫자를 설명하라(Explain the Number)](../../skills/principle-explain-the-number/SKILL.md)는 측정된 숫자를 누군가 신뢰하거나 보고하기 전에, 그 숫자를 제한하는 요인을 밝히고 다른 것을 측정했을 가능성을 배제합니다. [`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md)는 이를 실제 실행 결과로 답하는 일곱 가지 질문으로 바꿔 줍니다.

위임 원칙은 병렬 작업이 흐트러지지 않게 합니다.

- [컨텍스트 창을 지켜라(Guard the Context Window)](../../skills/principle-guard-the-context-window/SKILL.md)는 대량 읽기를 보조 에이전트에게 보내고 발견한 내용만 메인 채팅에 둡니다.
- [사람에게 막히지 마라(Never Block on the Human)](../../skills/principle-never-block-on-the-human/SKILL.md)는 되돌릴 수 있는 작업은 계속 진행하고 결과를 제시합니다.

그리고 메타 원칙이 하나 있습니다.

- [교훈을 구조에 새겨라(Encode Lessons in Structure)](../../skills/principle-encode-lessons-in-structure/SKILL.md)는 두 번 되풀이한 조언을 린트, 검사, 스크립트로 바꿉니다. [`/correct`](../../skills/correct/SKILL.md)가 이를 저장소 전체에 적용하는 모습은 [나에게 맞게 만들기](./09-make-it-yours.md#fix-the-environment-with-correct)에 나와 있습니다.

목록을 외우지 마세요. 지금은 훑어보기만 하고, 여기 있는 이름 하나가 막아 줄 수 있었을 일을 에이전트가 하는 것을 발견할 때 다시 돌아오세요. 그렇게 해야 어휘가 몸에 붙습니다.

다음: [나에게 맞게 만들기](./09-make-it-yours.md).
