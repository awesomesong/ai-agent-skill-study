# 나에게 맞게 만들기

poteto-mode는 한 사람의 스타일입니다. 그 아래에 있는 플레이북, 라우팅, 모델 역할은 여러분의 스타일에서도 똑같이 잘 동작합니다. 이 페이지는 개인 모드 생성하기, 세션에서 교훈 포착하기, 에이전트가 같은 실수를 반복하지 않도록 저장소 고치기, 에이전트용 산문 쳐내기, 초점이 분명한 스킬 저술하기, 스킬 변경을 믿기 전에 테스트하기를 다룹니다.

생각보다 작게 시작하세요. 첫날부터 스킬이 많을 필요는 없고, 이 플러그인 전체도 필요 없습니다. 평범하게 프롬프트하고, 에이전트가 어디서 실패하는지 지켜보다가, 같은 실패가 두 번 나타나면 스킬이나 검사를 추가하세요.

## `/automate-me`로 나만의 모드 생성하기

```text
/automate-me
```

스타일을 직접 설명할 필요가 없습니다. [`/automate-me`](../../skills/automate-me/SKILL.md)가 여러분의 이력에서 스타일을 읽어내기 때문입니다. 현재 작업 공간의 최근 대화 기록을 훑어서 답변, 위임, 검증, 코드, 글, 프로세스에 대해 반복되는 선호를 찾고, 어떤 패턴이 정말 여러분다운지 묻습니다. 그다음 Cursor의 내장 `create-skill` 흐름으로 `.cursor/skills/<your-name>-mode/SKILL.md` 초안을 작성하고, 초안을 [`/unslop`](../../skills/unslop/SKILL.md)에 통과시킨 뒤, 워크트리에서 PR을 열어 다른 변경처럼 검토할 수 있게 합니다.

습관이 달라질 때마다 다시 실행하세요.

```text
/automate-me update my mode skill with everything since its last edit
```

업데이트 모드는 스킬이 마지막으로 바뀐 이후의 이력만 훑습니다. 여러분이 반박하지 않은 규칙은 유지하고, 새로운 증거가 있는 규칙은 고치며, 새 패턴에 대해서만 섹션을 추가합니다.

## `/reflect`로 세션의 교훈 포착하기

무언가를 배운 작업이 끝난 직후 다음을 실행하세요.

```text
/reflect that took way too long. capture what we learned so the next run doesn't repeat it.
```

[`/reflect`](../../skills/reflect/SKILL.md)는 대화 기록을 읽고, 앞으로 에이전트의 작업을 바꿀 교훈만 남기며, 제안을 `Accepted`, `Rejected`, `Backlog`로 분류합니다. 스킬을 바꾸기 전에 여러분의 승인을 기다립니다. 앞으로의 결정을 바꿀 제안만 승인하세요. 이상했던 세션 하나는 일화일 뿐 규칙이 아닙니다.

## `/correct`로 환경 고치기

같은 실수 때문에 에이전트를 거듭 바로잡고 있다면, 고칠 곳은 다음 프롬프트가 아니라 저장소입니다. 얼마나 잘 버티는지를 기준으로 선택지에 순위를 매기세요.

1. 아키텍처나 더 나은 데이터 구조로 그 실수를 불가능하게 만듭니다.
2. 타입으로, 또는 오류 메시지가 해결책을 알려 주는 린트나 CI 검사로 막습니다.
3. 테스트로 잡습니다.
4. 문서나 에이전트 규칙으로 적어 둡니다. 에이전트가 규칙을 건너뛰어도 아무것도 실패하지 않으므로 이것이 마지막입니다.

사람의 검토는 목록에 없습니다. 모든 PR에서 같은 실수를 잡아내야 하는 검토자가 바로 이 방식이 해결하려는 문제이기 때문입니다. 일은 [`/correct`](../../skills/correct/SKILL.md)가 합니다.

```text
/correct agents keep calling the database client directly instead of going through the repository layer
```

최근 커밋, 되돌린 변경, 검토 댓글, 우회책을 설명하는 주석을 읽고 실수를 부류별로 묶습니다. 부류는 두 번 일어나면 인정됩니다. 가장 자주 발생하는 부류부터 작동하는 가장 높은 수준에서 커밋 하나씩 고치고, 새 검사가 실제 과거의 실수에서 실패함을 증명합니다. 또한 에이전트 지침 파일에 각 규칙과 그것을 강제하는 수단을 짝지은 표를 유지하므로, 아무것도 강제하지 않는 규칙은 반복으로 드러납니다. 답변은 각 부류와 그 증거, 선택한 수준, 더 높은 수준이 통하지 않은 이유를 나열합니다.

인수 없이 실행하면 이력에서 스스로 부류를 찾아냅니다. `/reflect`와 `/correct`는 일을 나눠 맡습니다. `/reflect`는 한 세션에서 스킬을 개선합니다. `/correct`는 실수 부류가 되돌아오지 못하도록 저장소를 바꿉니다. 수정이 새로운 경계를 만드는 일이라면 `/architect`와 함께 쓰세요. [여러 프로젝트를 병렬로 돌리기](./07-overnight.md#run-many-projects-in-parallel)에는 저장소 전체에 걸쳐 둘 다 수행하는 프롬프트가 있습니다.

## `/no-prose`로 에이전트용 산문 쳐내기

```text
/no-prose
```

[`/no-prose`](../../skills/no-prose/SKILL.md)는 범위 안의 구조화되지 않은 에이전트용 마크다운(`AGENTS.md`, `CLAUDE.md`, `.cursor/rules/**`, `.cursor/skills/**`, 아키텍처 문서)을 감사하고, 기계적으로 강제할 수 있는 주장은 코드, 타입, 린트, 테스트로 옮기며, 코드나 기존 검사가 이미 강제하는 주장은 삭제합니다. 산문이 남으면 [평가 플레이북](../../skills/poteto-mode/playbooks/eval.md)에 따라 3-arm 블라인드 제거 실험(ablation)을 실행하고, 사전 등록한 쳐내기 기준에 미달하는 텍스트는 모두 삭제합니다.

`/correct`와 `/no-prose`는 일을 나눠 맡습니다. `/correct`는 반복되는 에이전트의 실수에서 출발해 수정을 코드로 옮깁니다. `/no-prose`는 기존 문서, 규칙, 스킬을 위에서 아래로 감사하고 블라인드 제거 실험을 통과하지 못한 산문을 삭제합니다.

## 초점이 분명한 스킬 저술하기

담아내고 싶은 워크플로를 이미 알고 있다면 다음과 같이 합니다.

```text
/poteto-mode write a skill for verifying database migrations in this repo
```

스킬 작성은 [스킬 저술 또는 수정 플레이북](../../skills/poteto-mode/playbooks/authoring-a-skill.md)과 매칭되며, 이 플레이북은 Cursor의 내장 `create-skill`을 거치고, 머리말과 링크를 검증하고, 결과를 PR 열기 플레이북으로 내보냅니다. 에이전트용 산문은 사람용 산문보다 기준이 높습니다. 도움이 안 되는 문장은 미래의 어떤 에이전트가 따르는 지시가 되기 때문입니다. `SKILL.md`를 즉흥적으로 쓰지 말고 플레이북이 그 기준을 지키게 하세요.

두 가지 특수한 경우에는 전용 생성기가 있습니다. 앱을 구동하고 동작을 증명해야 하는 스킬은 검증 스킬이므로, 대신 [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md)과 [`/maintain-verification-skill`](../../skills/maintain-verification-skill/SKILL.md)을 쓰세요. 모델 체커, 증명, 또는 다른 검증기로 코드의 속성을 검사하는 스킬은 형식 검증 스킬이므로, [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md)과 [`/maintain-formal-verification-skill`](../../skills/maintain-formal-verification-skill/SKILL.md)을 쓰세요. 두 종류 모두 [검증하고 출시하기](./06-verify-and-ship.md#prove-a-property-with-a-formal-verification-skill)에서 다룹니다.

## `/technical-writing`으로 기준에 맞춰 문서 쓰기

여러분이 내놓는 글이 스킬만은 아닙니다. 문서, RFC, 읽어보기 파일, PR 설명, 커밋 메시지에는 다음을 쓰세요.

```text
/technical-writing review the readme changes
```

[`/technical-writing`](../../skills/technical-writing/SKILL.md)은 계층적인 기준을 적용합니다. 목표는 피곤한 엔지니어도 한 번 읽고 이해하는 글입니다. 먼저 문서의 유형(튜토리얼, 하우투, 레퍼런스, 설명)을 고른 뒤 문장 단위로 따라갑니다. 누가 무엇을 하는가, 문장 하나에 생각 하나, 두 가지로 읽히는 것은 없게. 여러분이나 에이전트가 방금 쓴 글을 검토하는 데 쓰거나, 문서를 요청할 때 미리 이름을 지정하세요.

## 스킬 변경을 블라인드로 테스트하기

스킬 수정은 앞으로의 모든 세션에 영향을 주므로, 그것이 곧 하나의 실험인 것처럼 테스트하세요. 다른 사람의 스킬을 도입할 때도 마찬가지입니다. 유지하기 전에 그것이 여러분의 작업에서 에이전트를 더 낫게 만드는지 확인하세요.

```text
/poteto-mode run the eval playbook on this skill change. same task for both variants, candidates stay blind.
```

스킬이 계속 빗나가고 어떻게 해야 하는지 알고 있다면, 한 작업에서 바꾸고 테스트하세요.

```text
/poteto-mode update the review skill so it flags missing migrations, and eval the change.
```

평가를 처음부터 요청하면 수정이 정직하게 유지됩니다. 나쁜 세션 하나에서 쓴 수정은 그 세션에 과적합하기 쉽고, 수정이 많이 쌓이면 스킬이 표류합니다. 평가는 그 표류를 출시 전에 잡아냅니다.

[평가 플레이북](../../skills/poteto-mode/playbooks/eval.md)은 관찰자 효과라는 하나의 실패 양상을 중심으로 설계되어 있습니다. 평가받고 있음을 아는 에이전트는 다르게 행동합니다. 그래서 후보 에이전트들은 정리된 디렉터리에서 자연스러워 보이는 작업을 받고, "eval"이나 "candidate"라는 말도, 서로의 존재도 알지 못합니다. 한 명의 심사자가 중립적인 라벨 아래 모든 출력을 채점하며, 체인 따르기는 후보가 주장하는 것이 아니라 실제로 읽은 파일을 근거로 채점됩니다.

판정을 받아들이기 전에 모든 출력을 직접 읽으세요. 심사자와 의견이 다르다면 여러분의 판단보다 먼저 채점 기준표를 의심하세요.

## `/make-bot-ui`로 봇 UI 만들기

Grok Bot 사용자를 위한 상황별 스킬이 하나 있습니다. [`/make-bot-ui`](../../skills/make-bot-ui/SKILL.md)는 버튼을 누르면 웹훅 루틴을 통해 봇을 깨우는 작은 페이지를 만듭니다. 예를 들어 검토 대기열을 스와이프하면서 스와이프마다 봇에게 해당 항목을 처리하게 시킬 수 있습니다. 여러분 머신의 서버가 웹훅의 발신자 키를 쥐고 있으므로 키가 브라우저나 채팅에 노출되지 않습니다. 이 스킬은 페이지를 Tailscale로 노출하는 방법도 다룹니다.

**함정:** 스킬이 오작동한다고 작업 도중에 스킬을 수정하지 마세요. 별도의 PR에서 고치고 작업은 계속 진행하세요. 기능 작업에 뒤섞여 출시되는 스킬 수정은 검토에서 보이지 않고 평가도 불가능합니다.

다음: [레시피와 함정](./10-recipes-and-pitfalls.md).
