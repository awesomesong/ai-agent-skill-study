# `/poteto-mode`로 작업 보내기

`/poteto-mode`는 정문입니다. 목표를 주면 스물두 개의 플레이북 중 하나와 맞추고, 그 플레이북의 단계를 할 일 목록에 복사한 뒤, 단계가 필요로 할 때마다 다른 스킬을 호출합니다. 이 페이지에서는 좋은 프롬프트가 어떤 모습인지, 그리고 실제로는 얼마나 적게 써도 되는지 배웁니다.

![기관사가 스위치 레버를 당겨, 레일 위 핸드카를 탄 로봇들을 불 켜진 출구 쪽으로 보냅니다. 위에는 BUG FIX, FEATURE, INVESTIGATION이 적힌 /poteto-mode 출발 안내판이 있습니다.](./images/router.jpg)

## 프롬프트에 일어나는 일

```mermaid
flowchart TD
    A[Your prompt] --> B[poteto-mode]
    B --> C[Read the Principles section]
    C --> D{Match the task}
    D -->|Read-only question| E[Investigation]
    D -->|Defect| F[Bug fix]
    D -->|New behavior| G[Feature]
    D -->|Structure only| H[Refactoring]
    D -->|Measured slowness| I[Perf issue]
    D -->|Large work or no match| J[figure-it-out]
    E --> K[Verify and report]
    F --> K
    G --> K
    H --> K
    I --> K
    J --> K
```

다이어그램에는 흔한 경로만 나와 있습니다. 이 밖에도 지표 끌어올리기(hillclimbing), 런타임 증상과 수집한 트레이스 진단, 프로토타입, 시각 일치, 스킬 작성과 평가, 자율 실행, PR 열기, PR이나 스택을 병합 가능한 상태가 될 때까지 돌보기, 검증된 스택 배포, PR 대기열이나 스택을 자동 조종으로 돌리기, 세션 이어받기, 안전하게 멈추기, 다단계 계획, 워크트리 정리를 위한 플레이북이 있습니다. 전체 목록은 [플레이북 디렉터리](../../skills/poteto-mode/playbooks/)에 있습니다.

## 의식이 아니라 목표를 말하세요

명세를 쓸 필요는 없습니다. 무엇이 잘못됐는지, 또는 무엇을 원하는지를 말하고, 이미 알고 있어서 에이전트의 시간을 아껴 줄 내용이 있으면 덧붙이세요.

```text
/poteto-mode users get two notifications after a retry. repro first, then fix and verify.
```

이것은 버그 수정(Bug fix) 프롬프트입니다. "repro first"는 예의가 아니라 실제 제약이고, 플레이북은 이를 지킵니다. 할 일 목록이 버그 수정 단계로 채워지는 것을 지켜보세요.

## 프롬프트에 넣을 것

쓸모 있는 프롬프트에는 최대 다섯 가지가 들어가며, 각각 한 문장이면 충분합니다.

- **목표.** 무엇이 잘못됐는지, 또는 무엇을 원하는지 말합니다.
- **완료 확인.** 통과와 실패가 가려져야 합니다. "더 낫게 만들어 줘"나 "한 시간 동안 작업해 줘"는 확인 기준이 아닙니다.
- **보고 싶은 증거.** 실제 명령 출력, 흐름을 찍은 영상, 저장된 값, 또는 전후 수치를 요청하세요.
- **이미 아는 것.** 증상, 재현 단계, 로그 한 줄, 링크 하나가 에이전트의 탐색 수고를 덜어 줍니다.
- **실제 제약.** "repro first", "아직 코드를 바꾸지 마", "동작 변경 없음", "진행하기 전에 내가 검토하게 해 줘"는 각각 에이전트의 행동을 바꿉니다.

다섯 가지가 모두 들어간 프롬프트 하나는 이렇습니다.

```text
/poteto-mode the csv export drops its last row since yesterday's deploy. failing job id is 4812. repro first, then fix. done means the 60k-row fixture exports every row. show me the row counts before and after.
```

빼는 편이 좋은 것이 두 가지 있습니다.

- **방법.** 달성할 것을 말하고, 에이전트가 당신이 고를 길보다 나은 길을 찾을 여지를 남기세요. 스킬 목록도 마찬가지입니다. 아래 함정에서 다룹니다.
- **처음에는 원인에 대한 당신의 가설.** 추측을 말하면 탐색이 당신이 가리킨 곳으로 좁혀집니다. 직감을 공유하기 전에 에이전트가 먼저 문제를 다시 설명하게 하세요.

긴 스레드나 모호한 버그처럼 잡음이 많은 보고서라면 다시 설명하기를 첫 단계로 만드세요.

```text
/poteto-mode read this thread. restate the underlying issue in your own words, in plain english. don't change any code yet.
```

잘못 이해했다면 코드가 생기기 전에 다시 설명한 글에서 드러납니다. 거기서 바로잡으면 잘못된 수정 대신 메시지 한 번으로 끝납니다. 플레이북 없이 다시 설명하기만 하고 싶다면 [`/in-your-own-words`](../../skills/in-your-own-words/SKILL.md)를 실행하세요. 에이전트가 이해한 당신의 목표와, 풀려는 문제를 다시 설명해 줍니다.

프롬프트가 제대로 겨냥했는지 확신이 없을 때는 보내기 전에 [`/sharpen`](../../skills/sharpen/SKILL.md)을 실행해 보세요.

```text
/sharpen write a migration guide for the v2 config format.
```

에이전트는 최고의 전문가라면 당신이 요청하지 않았어도 할 일, 그가 출발점으로 삼을 가장 날것의 자료, 사용할 방법과 도구, 그리고 당신이나 에이전트가 아닌 무엇이 결과가 옳음을 보여 줄지를 말해 줍니다. 그런 다음 정확히 그것을 요청하도록 프롬프트를 다시 씁니다. 더 크게가 아니라 더 깊게 씁니다. 다시 쓴 프롬프트는 실험으로 결정할 수 있는 선택은 에이전트가 프로토타입으로 만들어 보고 관찰한 결과를 바탕으로 옵션을 추천하게 하며, 제품과 취향에 관한 선택은 당신에게 남겨 둡니다. 작업 자체는 하지 않습니다. 다시 쓴 것을 읽은 뒤 `/poteto-mode` 등으로 보내세요.

찾는 것이 무엇인지 이름을 댈 수 없다면 먼저 자신의 설명과 파일에 [`/reframe`](../../skills/reframe/SKILL.md)을 실행하세요.

```text
/reframe the settings page saves some fields right away and others only on submit, and people lose edits.
```

에이전트는 전문가 용어 8~12개를, 각각이 당신이 만들 것을 얼마나 바꿀지 기준으로 순위를 매겨 줍니다. 용어마다 그것이 가리키는 당신 설명의 부분, 그 용어를 쓰는 실제 프로젝트(링크 확인 완료), 그리고 그것으로 에이전트에게 무엇을 요청할 수 있는지가 함께 나옵니다. 같은 문제를 다른 이름으로 풀어 낸 이웃 분야 두세 곳에서도 용어를 빌려 오고, 각 비유가 어디서 맞지 않는지도 말해 줍니다. 그런 다음 새 단어로 당신의 설명을 다시 씁니다. 다시 쓴 것을 보내거나, 그것에 `/sharpen`을 실행하세요.

## 후속 요청은 짧게

대화가 이미 맥락을 담고 있으면 프롬프트는 거의 아무것도 아닌 크기로 줄어듭니다. 다음 중 무엇이든 충분합니다.

```text
/poteto-mode do it
```

```text
continue
```

```text
keep going until done
```

짧아도 되는 이유는 플레이북이 구조를 갖고 있고, 커스텀 모드(Custom Mode)가 매 턴 `/poteto-mode`를 컨텍스트에 유지하기 때문입니다. 시작하는 방법은 [pstack 설정](./01-setup.md#run-your-first-task)에 나와 있습니다. 당신의 말은 의도를 전달하고, 스킬은 엄밀함을 전달합니다.

## "new task"로 작업 바꾸기

긴 채팅에는 지난 작업의 맥락이 쌓입니다. 주제를 바꿀 때는 그렇게 말하세요.

```text
/poteto-mode new task. figure out why the cache entry survives logout. don't change any code yet.
```

"new task"는 `/poteto-mode`에게 이전 플레이북을 이어 가지 말고 다시 맞추라고 알려 줍니다. "don't change any code yet"은 이번 작업을 조사(Investigation)에 고정합니다. 이 두 문구가 없으면 기능(Feature) 도중이던 모드는 당신의 질문을 다음 기능 단계로 받아들이기 쉽습니다.

## 병렬 작업에는 전용 머신을 주세요

한 컴퓨터에서 한 저장소를 대상으로 에이전트 여러 개를 돌리면 작업 트리, 포트, 빌드 출력을 두고 서로 충돌합니다. 가장 깔끔한 격리는 [클라우드 보조 에이전트](https://cursor.com/docs/subagents#cloud-subagents)입니다. 각자 자기 VM과 브랜치를 받으므로 당신의 머신을 건드리지 않고 의존성을 설치하고, 앱을 실행하고, 결과를 영상으로 기록할 수 있습니다. 작업 앞에 `/in-cloud`를 입력하거나, 부모 채팅에 작업을 클라우드 보조 에이전트에게 넘기라고 요청하세요.

작업이 로컬에 있어야 한다면 처음부터 워크트리를 요청하세요.

```text
/poteto-mode new task. branch off <base> in a fresh worktree, then port the parser change there.
```

작업마다 브랜치와 워크트리가 따로 있으면 어떤 에이전트도 다른 에이전트의 파일을 짓밟지 않습니다. 워크트리는 디스크와 머신 자원을 쓰므로 노트북에서는 동시에 몇 개밖에 돌리지 못합니다. [PR 열기 플레이북](../../skills/poteto-mode/playbooks/opening-a-pr.md)은 코드 변경에 대해 이미 워크트리에서 작업하므로, 특정 기준이나 위치가 중요할 때만 따로 말하면 됩니다.

워크트리는 쌓입니다. 디스크가 부족해지면 이렇게 물어보세요.

```text
/poteto-mode what's eating my disk? prune the worktrees that are safe to prune.
```

[워크트리 정리 플레이북](../../skills/poteto-mode/playbooks/worktree-cleanup.md)은 모든 워크트리를 병합 상태, 커밋되지 않은 작업, 아직 그것을 건드리는 채팅이 있는지에 따라 분류합니다. 그 증거로 안전하다고 확인된 것만 삭제하고, 커밋되지 않은 작업이 있는 것은 당신의 판단을 기다리며 멈춥니다.

## 돌려 두고 떠나기

자리를 비울 때는 완료가 무엇인지 말하고 떠나세요.

```text
/poteto-mode im stepping away. keep going until the migration check reports zero old callers. log your decisions.
```

나중에 검토할 작업은 [`/figure-it-out`](../../skills/figure-it-out/SKILL.md)으로 보내집니다. 이 스킬이 실행의 단계를 설계하고 [`/show-me-your-work`](../../skills/show-me-your-work/SKILL.md) 결정 로그를 남깁니다. 밤샘 작업의 전체 약속은 [자는 동안 작업 돌리기](./07-overnight.md)에서 다룹니다.

**함정:** 프롬프트에 스킬을 나열하지 마세요("/architect를 쓰고, 그다음 /arena, 그다음 /interrogate..."). 플레이북이 이미 순서를 정해 두었고, 손으로 쓴 순서는 플레이북이 유지했을 단계를 뒤섞거나 빠뜨리기 쉽습니다. 특정 선택을 덮어쓰고 싶을 때만 스킬 이름을 쓰세요.

전체 라우팅 규칙은 [`poteto-mode`](../../skills/poteto-mode/SKILL.md) 자체를 읽어 보세요.

다음: [코드 이해하기](./03-understand.md).
