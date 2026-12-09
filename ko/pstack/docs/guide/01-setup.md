# pstack 설정하기

이 페이지에서는 플러그인을 설치하고, pstack이 쓸 모델을 고르고, 첫 작업을 실행합니다. 설정은 명령 하나와 짧은 대화로 끝납니다.

## 플러그인 설치

Cursor 채팅에서 다음을 실행합니다.

```text
/add-plugin pstack
```

Cursor가 플러그인이 설치되었음을 알려 줍니다.

Claude Code에서는 `/plugin marketplace add cursor/plugins`를 실행한 다음 `/plugin install pstack@cursor-plugins`를 실행합니다. Claude Code는 플러그인 명령에 접두사를 붙이므로, 이 가이드의 모든 명령에는 거기서 `pstack:` 접두사가 붙습니다. 예를 들어 `/pstack:setup-pstack`은 모델 규칙을 `~/.claude/rules/pstack-models.md`에 씁니다. 그 밖의 차이는 [Claude Code 어댑터](../harness/claude-code.md)에서 다룹니다.

## 모델 고르기

다음을 실행합니다.

```text
/setup-pstack
```

[`/setup-pstack`](../../skills/setup-pstack/SKILL.md)은 사용할 수 있는 모델을 찾아내고, 추론 예산을 묻고, 각 역할(코드 위임, 판단, 검토 패널)을 보여 준 뒤 원하는 것을 묻습니다. 질문에 답하면 됩니다. 그러면 모든 pstack 스킬이 읽는 작은 규칙인 `~/.cursor/rules/pstack-models.mdc`를 씁니다.

기본값은 `large` 예산과 같습니다. 코드, 글쓰기, 판단은 `xhigh` 추론의 Opus 5.5로 실행하고, 검토 패널과 swarm 작업자는 `high`로 실행합니다. `xhigh`를 넘겨 실행하는 역할은 없습니다. 검토 패널 밖에서 Fable 5.2는 작업에 이름을 지정했을 때, 또는 같은 브리프로 Opus 5.5를 두 번 실행해 모두 검사에 실패했을 때만 실행됩니다. `medium`은 각 역할을 한 단계, `small`은 두 단계 낮추며, 둘 다 토큰을 덜 씁니다.

신경 쓰는 부분만 바꾸면 됩니다. 규칙에 줄이 없는 역할은 스킬의 기본값을 유지합니다. 기본값으로 되돌리려면 그 역할의 줄을 지우세요. `/setup-pstack`을 다시 실행해도 기본값과 다른 모델을 쓰는 역할은 그대로 유지됩니다. 기본값이 바뀌었을 때 그 전에 쓴 규칙은 `/setup-pstack`을 다시 실행하기 전까지 옛 기본값을 계속 고정합니다. 다시 실행하면 알아볼 수 있는 옛 기본값을 교체하면서 어떤 값을 바꿨는지 알려 주고, 나머지 선택은 유지합니다. 알아보지 못하는 고정값을 없애려면 그 역할의 줄이나 파일을 먼저 지우세요.

Auto를 쓰면 어떻게 되는지 궁금할 수 있습니다. 역할을 `inherit-parent` 또는 `auto`로 설정하면 pstack은 보조 에이전트의 `model` 필드를 생략하고, 보조 에이전트는 부모 채팅의 모델을 물려받습니다. 두 값은 같은 뜻이며, 어느 쪽도 모델 슬러그가 아닙니다. 패널 역할의 값은 목록이고 항목마다 보조 에이전트가 하나씩 실행되므로, 목록 길이가 패널 크기를 정합니다. 설정은 `swarm workers`도 구성합니다. 경쟁(race)이 팔마다 모델을 지정하지 않는 한, 이것이 모든 `/swarm` 작업자의 기본 모델입니다.

## 검증 제안을 받아들일지 정하기

설정이 끝날 때 `/setup-pstack`은 프로젝트에서 앱 동작을 증명할 방법, 즉 `verify-*` 스킬이나 기존 하네스를 찾습니다. 둘 다 없으면 [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md)로 하나 만들어 보겠냐고 한 번 제안합니다.

수락하면 `.cursor/skills/verify-<app>/`을 씁니다. 사용자가 하듯이 에이전트가 앱을 직접 조작하도록 가르치는 프로젝트 로컬 스킬입니다. 넘겨주기 전에 이 스킬이 작동하는지 한 번 증명합니다. 거절하면 설정은 다음으로 넘어갑니다. `/create-verification-skill`은 언제든 직접 실행할 수 있습니다. 자세한 내용은 [검증하고 출시하기](./06-verify-and-ship.md#create-a-project-verification-skill)에서 다룹니다.

pstack이 처음이라면 수락하세요. 스스로 작업을 확인할 수 있는 에이전트는 확인이 통과할 때까지 계속 진행합니다. 그렇지 못한 에이전트는 모든 결과를 사람이 직접 확인하도록 돌려보냅니다. 이 가이드의 모든 내용 중에서 검증 스킬의 효과가 가장 큽니다.

그다음 프로젝트에 이미 형식 검증 스킬이 없다면, 설정은 [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md)로 형식 검증 스킬을 만들어 보겠냐고 한 번 제안합니다. 테스트는 누군가 써 둔 경우만 확인합니다. 형식 검증 스킬은 "작업이 동시에 두 번 실행되지 않는다" 같은 코드의 핵심 속성 하나를 정해진 범위 안의 모든 경우에서 확인합니다. 코드에 동시성, 재시도, 상태 기계, 파서가 있어서 버그의 대가가 크고 테스트가 문제의 경우에 거의 닿지 못한다면 수락하세요. 그렇지 않다면 거절하고, 상황이 바뀌면 나중에 실행하세요. 자세한 내용은 [검증하고 출시하기](./06-verify-and-ship.md#prove-a-property-with-a-formal-verification-skill)에서 다룹니다.

설정이 끝나면 새 채팅을 시작하세요. 모델 규칙은 새 세션에 적용됩니다.

## 비용 관리하기

pstack은 보조 에이전트와 검토 패널에 토큰을 더 씁니다. 엄격함의 대가입니다. 덜 쓰려면 다음을 따르세요.

- `/setup-pstack`을 다시 실행해 더 작은 추론 예산이나 더 저렴한 모델을 고릅니다. 메인 채팅에는 강한 모델을, 코드 역할에는 더 저렴하고 빠른 모델을 쓰는 구성이 좋습니다.
- 역할을 `auto` 또는 `inherit-parent`로 설정해 채팅 자체의 모델로 실행하게 합니다.
- 패널 목록을 줄입니다. 항목마다 보조 에이전트가 하나씩 실행됩니다.
- `/poteto-mode`는 엄격함이 필요한 작업에 아껴 둡니다. 작고 뻔한 수정에는 필요 없습니다.

## 첫 작업 실행하기

실제 작업이지만 작은 것을 골라, 동료에게 설명하듯 적습니다.

```text
/poteto-mode 이 명령에 --json 플래그를 추가해 줘. 텍스트 출력은 바이트 단위로 똑같이 유지해. 둘 다 검증해.
```

할 일 목록을 지켜보세요. 처음 항목들은 이 프롬프트에 맞는 Feature 플레이북, 즉 일치한 플레이북의 단계를 복사해 넣은 것입니다.

이제부터는 평소처럼 후속 요청을 입력하면 됩니다. 채팅 내내 `/poteto-mode`를 켜 두려면 `/` 메뉴에서 Enter 대신 Option+Enter(Mac) 또는 Alt+Enter(Windows)로 고르세요. 그러면 [커스텀 모드](https://cursor.com/docs/skills#using-a-skill-as-a-custom-mode)가 되어 종료할 때까지 매 턴마다 컨텍스트에 남습니다. 커스텀 모드는 Agents Window와 CLI에서 쓸 수 있습니다. 그냥 Enter를 누르면 스킬이 메시지 하나에만 붙고, 채팅이 이어질수록 희미해집니다.

다음: [`/poteto-mode`로 작업 보내기](./02-poteto-mode.md).
