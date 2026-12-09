# 자는 동안 작업 돌리기

지금까지의 모든 내용이 결실을 맺는 곳입니다. 자기 작업을 스스로 검증한다고 믿을 수 있는 에이전트라면 어려운 작업을 맡겨 두고 자리를 비울 수 있습니다. 그것을 안전하게 만드는 것은 희망이 아닙니다. 확인할 수 있는 종료 조건, 격리된 워크트리나 클라우드 에이전트, 아침에 감사할 결정 로그입니다.

![그녀가 문가에서 잘 자라고 손을 흔드는 동안 로봇들은 공장을 계속 돌리고 있고, 그중 한 로봇이 BUILD LOOP ACTIVE 표지판 아래의 DECISION LOG 벽 보드를 갱신하고 있다.](./images/overnight.jpg)

## 루프에 앞서 신뢰부터 얻기

믿지 못하는 루프는 검증되지 않은 작업을 더 빨리 만들어 낼 뿐이고, 어수선함은 반복할 때마다 불어납니다. 루프를 돌려 두고 떠나기 전에, 그럴 자격을 얻었는지 확인하세요.

- 그 작업을 직접 한 번 해 봤거나 에이전트가 하는 것을 지켜봐서, 좋은 결과가 어떤 모습인지 압니다.
- 에이전트가 사용자라면 쓸 도구와 신호, 즉 검증 스킬, 프로파일러, 로그를 갖고 있습니다.
- 모든 단계가 자기 작업을 입증하고, 작업이 기준에 못 미치면 라인을 멈출 수 있습니다.
- 대화 기록을 몇 개 읽어 보고, 반복되는 실패를 도구, 스킬, 검사로 바꿨습니다.

네 가지가 모두 충족된 뒤에만 루프를 자율로 만드세요. 그 전에는 지켜보면서 돌리세요.

## 밤샘 계약

좋은 인수인계에는 목표, 종료 조건, 권한, 비상 탈출구가 있습니다. 길 필요는 없습니다.

```text
/poteto-mode im going to bed. migrate every caller to the new parser in a fresh worktree off <base>.
done means zero old callers, all parser fixtures pass, old api deleted.
keep a decision log. don't ask me before committing.
/loop until done. if you're truly stuck after a few hours, stop and write up why.
```

각 줄이 무엇을 보장하는지 따라가 봅시다.

- "im going to bed"는 세션 오버라이드입니다. 에이전트가 묻기를 멈추고 계속 진행합니다.
- "done means..."는 목표를 매 반복마다 실행할 수 있는 검사로 바꿉니다.
- "fresh worktree off `<base>`"는 열어 둔 다른 작업과 충돌하지 않게 합니다.
- "don't ask me before committing"은 에이전트가 아니면 막혀 있을 권한 확인에 미리 답해 둡니다.
- `/loop`는 pstack 스킬이 아니라 Cursor의 내장 깨우기 메커니즘입니다. [자율 실행 플레이북](../../skills/poteto-mode/playbooks/autonomous-run.md)은 이를 사용해 이벤트나 하트비트 때마다 종료 조건을 다시 확인합니다.
- 비상 탈출구는 진짜 막다른 길에서 멈추고 이유를 적게 해 줍니다. 여덟 시간 동안 목표를 창의적으로 재해석하는 것보다 낫습니다.

자리를 비운 뒤에 이 작업을 검토하게 되므로, `/poteto-mode`는 이 작업을 [`/figure-it-out`](../../skills/figure-it-out/SKILL.md)으로 보냅니다. 이 스킬은 코드를 쓰기 전에 실행의 단계를 설계하고 결정 로그를 연결합니다.

실행을 일부러 멈추려면 에이전트에게 일시 중지하라고 하거나, 곧 오프라인이 되거나 Cursor를 다시 시작한다고 말하세요. [안전하게 일시 중지 플레이북](../../skills/poteto-mode/playbooks/pause-safely.md)은 현재 단계를 끝내거나 되돌리고, 작업 중 체크포인트를 커밋하고, 재개 메모를 씁니다. 새 채팅은 세션 이어받기 플레이북을 통해 그 메모에서 작업을 이어받습니다. "keep going"이라고 말해도 일시 중지는 발동하지 않습니다.

## 루프가 밤새 하는 일

```mermaid
flowchart TD
    A[Check the finish condition] --> B[Make the smallest justified change]
    B --> C[Verify against the real artifact]
    C --> D{Progress?}
    D -->|Yes| E[Commit]
    D -->|No| F[Discard]
    E --> G[Log one decision row]
    F --> G
    G --> A
```

반복할 때마다 변경 하나, 검사 하나, 로그 행 하나입니다. 도움이 되지 않은 변경은 그대로 두지 않고 버립니다. 정체기는 멈춤이 아니라 방향 전환을 뜻하며, 종료 조건을 슬그머니 느슨하게 해서 승리를 선언하는 일은 없습니다.

## 아침 감사

[`/show-me-your-work`](../../skills/show-me-your-work/SKILL.md)는 실행을 검토할 수 있게 만들어 줍니다. 각 행에는 시간, 단계, 결정, 이유, 증거 포인터, 결과가 `decisions.tsv`의 TSV로 기록됩니다(여러 실행이 한 디렉터리를 공유하면 `.audit/<task-slug>.tsv`). 기본적으로 로컬에만 남습니다. 작업이 야심 차서 검토자가 결과를 믿으려면 그 기록이 필요하다면 커밋하세요.

돌아오면 실행 내용을 검토 형식으로 요청하세요.

```text
/show-me-your-work catch me up on what you did last night
```

스킬은 요약을 돌려주기 전에 다른 모델 계열의 검토자를 띄워 기록과 대화 내용을 읽게 하고, 답변은 정밀하게 살펴볼 만한 항목을 나열한 Attention 섹션으로 끝납니다. 그 섹션을 먼저 읽고, 거기서 가리키는 로그 행을 읽으세요. 사용자는 밤 전체를 다시 읽는 것이 아니라 결정을 감사하는 것입니다.

감사가 아니라 간단한 상황 파악만 필요하다면, 작업을 돌린 채팅에서 [`/ketchup`](../../skills/ketchup/SKILL.md)을 실행하세요. 읽기만 하며, 마지막 메시지 이후에 무엇이 바뀌었는지를 작업이 만들어 낸 스크린샷과 작은 다이어그램과 함께 평범한 말로 알려 줍니다. 그다음 병합, 승인, 선택지 중 하나 고르기처럼 사용자의 결정을 기다리는 사안을 하나씩 나열하고, 각각에 대해 에이전트의 선택, 증거, 위험을 보여 주므로 답변만 보고도 결정할 수 있습니다.

## 밤에 작업 하나가 아니라 대기열이 있을 때

위의 계약은 작업 하나를 종료 조건 하나까지 끌고 갑니다. 어떤 밤에는 독립된 변경의 대기열이나 프로그램 전체처럼 더 많은 것이 있습니다. 플레이북 둘과 스킬 하나가 같은 신뢰를 더 큰 규모로 확장합니다.

[Autopilot-full](../../skills/poteto-mode/playbooks/autopilot-full.md)은 독립된 PR 대기열을 병합까지 돌립니다. PR마다 소유자 에이전트가 하나씩 배정되어 빌드에서 병합까지 끌고 가며, 어떤 소유자도 자기 판정만으로 병합하지 않습니다. 새 검증자 무리가 소유자의 코드 준비 완료 헤드를 점검합니다. 이후의 리베이스나 사소한 수정에는 새 검증자 한 명만 붙이고, 새로운 동작이나 큰 새 diff가 있을 때만 전체 무리를 다시 부릅니다. 병합되는 패치에 대한 깨끗한 판정만이 병합을 승인합니다.

```text
/poteto-mode full autopilot on this queue. each item is independent. i want them merged by morning.
```

[Autopilot-stack](../../skills/poteto-mode/playbooks/autopilot-stack.md)은 병합이 빠진 Autopilot-full입니다. 아침에 판정이 붙은 검증된 PR들이 기다리고 있고, 검토와 반영은 직접 합니다. PR은 자신이 기반으로 삼는 PR 위에만 쌓입니다. 무엇이든 병합되기 전에 작업을 직접 보고 싶다면 Autopilot-full 대신 이것을 고르세요.

```text
/poteto-mode autopilot these five changes, but don't merge. i'll land them in the morning.
```

여러 패키지에 걸친 마이그레이션 같은 프로그램 전체에는 전용 플레이북이 없습니다. `/poteto-mode`는 크거나 여러 영역에 걸친 작업을 [`/figure-it-out`](../../skills/figure-it-out/SKILL.md)으로 보내고, 이 스킬이 그 작업을 위해 엄밀한 실행 하나를 설계합니다.

```text
/poteto-mode migrate every package to the new store. own it until each one is converted and merged. i'll check in twice a day.
```

## 여러 프로젝트를 병렬로 돌리기

[Cursor Project](https://cursor.com/blog/projects)는 조정자 에이전트 하나에 지속되는 스레드를 줍니다. 조정자는 코드를 쓰지 않습니다. 기본적으로 클라우드에서 실행되는 보조 에이전트들을 지휘하므로, 노트북을 닫아도 작업이 계속됩니다. 조정자에게 보내는 프롬프트를 `/poteto-mode`로 시작하면 조정자가 띄우는 보조 에이전트들이 플레이북을 따릅니다. 조정자가 시작하는 각 에이전트는 먼저 [`worker.md`](../../skills/poteto-mode/worker.md)를 읽으므로, 작업자들은 시작 시점의 기준을 지키고, 되돌릴 수 있는 결정은 사용자에게 묻지 않고 스스로 내리며, 검토할 준비가 된 PR을 엽니다.

몇 가지 습관이 도움이 됩니다.

- 기능, 마이그레이션, 성능 개선, 기술 부채 정리처럼 작업 덩어리마다 자기만의 Project를 주세요. 여러 개를 나란히 돌릴 수 있습니다.
- 관련된 채팅을 끝난 것까지 포함해 Project로 끌어다 놓으세요. 그 안의 모든 에이전트에게 맥락이 됩니다.
- 병합하기 전에 PR마다 검증 무리를 붙이고, 대기열은 Autopilot-stack이나 Autopilot-full이 끌고 가게 하세요.
- 조정자에게 데이터로 뒷받침된 계획을 요청하고, 사용자에게 묻기 전에 열린 질문을 프로토타입으로 답하게 하세요.

프롬프트 하나로 조사부터 실행까지 Project 전체를 맡길 수 있습니다.

```text
/poteto-mode refactor this repo so its architecture is more agent friendly. use /correct and /architect on past commits and review comments to find the mistakes agents make most here. use /recall for context from past chats. answer open questions with prototypes instead of asking me. come back with a plan backed by real data. once i approve it, run it with autopilot-stack or autopilot-full, and ask me which.
```

## 루프가 스스로 시작하게 하기

위의 모든 루프는 여전히 사용자가 시작하기를 기다립니다. 예약된 자동화나 이벤트 기반 자동화는 그 단계를 없앱니다. 소프트웨어 유지보수는 이에 잘 맞는 단계들로 나뉩니다. 보고를 분류하고, 재현하고, 고치고, 수정을 검증합니다. 이런 라인을 믿을 만하게 만드는 규칙이 둘 있습니다.

- 모든 단계가 라인을 멈출 수 있습니다. 분류 단계는 보고가 의도된 동작이라고 판단할 수 있고, 재현 단계는 재현에 실패할 수 있으며, 수정 단계는 변경이 너무 위험하다고 판단할 수 있습니다. 이런 결과는 모두 유용합니다. 잘못된 작업이 다음 단계로 넘어가 되돌리는 비용이 더 커지는 것을 막아 주기 때문입니다.
- 모든 단계가 증거를 넘겨줍니다. 재현 단계는 고장 난 상태의 스크린샷과 영상을 첨부하고, 수정 단계는 전후 증거를 첨부합니다. 그러면 사람이 코드를 한 줄도 읽기 전에 에이전트가 올바른 것을 고쳤는지 확인할 수 있습니다.

pstack은 이것을 Slack 이슈 보고용 휴면 상태의 [자동화 팩](../../automations/benny/README.md)으로 제공합니다. 자동화 하나는 각 보고를 분류합니다. 다른 하나는 확인된 버그를 재현하고 작은 초안 수정을 준비할 수 있습니다. 에이전트에게 [`FOR_AGENTS.md`](../../automations/benny/FOR_AGENTS.md)를 가리키고 대상 저장소를 알려 주면 설정됩니다.

**함정:** 기간은 종료 조건이 아닙니다. "4시간 동안 이 작업을 해"라고 하면 에이전트가 확인할 것이 아무것도 없고, 아침에 결과가 아니라 네 시간 동안의 움직임만 보게 됩니다. `/loop`에는 통과나 실패가 나는 술어(predicate)를 주세요.

다음: [원칙 이름으로 방향 잡기](./08-principles.md).
