---
name: setup-pstack
description: pstack이 역할별로 사용할 모델과 추론 예산을 설정합니다. 사용 가능한 모델을 감지하고, 스킬 기본값을 덮어쓰는 항상 적용 규칙을 작성합니다. /setup-pstack, "configure pstack models", "pstack budget", 또는 pstack의 모델 선택을 바꿀 때 사용합니다.
---

# pstack 설정

`~/.cursor/rules/pstack-models.mdc`를 작성합니다. pstack의 역할별 모델을 지정하는 항상 적용(always-applied) 규칙입니다.

## 단계

### 1. 사용 가능한 모델 감지

이 세션에서 `Task` 보조 에이전트에 전달할 수 있는 모델 슬러그를 나열하세요. 이것이 신뢰할 수 있는 출처입니다. Cursor가 사용자의 사용 권한이 있는 모델을 나열하는 모델 API나 CLI도 제공한다면, 완전성을 위해 그쪽을 우선하세요. 하나도 감지하지 못하면 사용자에게 접근 가능한 슬러그를 붙여 넣어 달라고 요청하세요. 사용 가능함을 확인하지 못한 실제 슬러그는 절대 쓰지 마세요. 별칭 `inherit-parent`와 `auto`는 감지된 슬러그가 아니어도 항상 유효합니다.

### 2. 현재 상태 불러오기

기본 역할-모델 매핑은 아래 5단계에 나오는 규칙의 형태입니다. `~/.cursor/rules/pstack-models.mdc`가 이미 있다면 읽어서, `# budget` 줄과 역할별 값을 현재 선택으로 취급하세요. 없으면 그 기본값에서 시작하세요. 역할이 5단계에 없는 줄, 예를 들어 `hardest tasks`, `architect runners`, `reflect tooling`, `why investigators`는 폐기된 역할의 것입니다. 삭제하세요.

예전 기본값은 패널 자리에 다른 Gemini 모델을, 그다음에는 `gemini-4-neon-high`를 넣었습니다. 따라서 어떤 규칙에서든 패널 역할(`arena runners`, `arena cross-judge pool`, `interrogate reviewers`)에 `gemini-4-neon-high` 항목이나 `gemini-4-neon-*`가 아닌 `gemini-4-*` 항목이 있으면 옛 기본값입니다. 각각을 `gemini-4-neon-xhigh`로 바꾸세요. 다른 수준의 Gemini 4 Neon 항목은 사용자의 선택이므로 그대로 두세요. 어떤 항목을 교체했는지 사용자에게 알리세요.

`# defaults: 3` 줄이 없는 규칙은 이전 설정에서 온 것입니다. 그 설정은 모든 역할에 줄을 썼으므로, 일부 값은 선택이 아니라 옛 기본값입니다. 3단계 전에 다음 값을 교체하세요.

- `arena cross-judge pool` 목록이 정확히 `claude-fable-*` 항목 하나, `claude-opus-*` 항목 하나, `gemini-*` 항목 하나(순서 무관)라면 5단계의 해당 역할 목록으로 바꿉니다. Fable과 Opus는 같은 벤더이므로, Fable 항목은 Opus 항목도 판정할 수 있는 경우에만 판정할 수 있었습니다.
- `# budget: unlimited` 줄은 `large`로 바꿉니다. `xhigh`보다 높게 실행되는 역할이 없기 때문입니다.
- 규칙에 `# defaults: 2` 줄도 없다면, 옛 슬러그는 `grok-*`와 일치하는 것입니다. `feature, refactoring`, `bug-fix`, `perf-issue`, `hillclimb`, `swarm workers`에 있는 옛 슬러그는 5단계의 해당 역할 기본값으로 바꿉니다. 패널 역할(`arena runners`, `arena cross-judge pool`, `interrogate reviewers`)에서 정확히 `claude-opus-*` 항목 하나와 옛 슬러그 하나(순서 무관)로 된 목록은 5단계의 해당 역할 목록으로 바꿉니다. 그 밖의 목록에서는 각 옛 슬러그를 `claude-opus-5-5-high-fast`로 바꿉니다.

그 밖의 값은 모두 사용자의 선택이므로 그대로 둡니다. 다른 역할에 있는 옛 슬러그와 모든 `inherit-parent`, `auto` 값도 포함됩니다. 어떤 값을 교체했는지 사용자에게 알리세요.

### 3. 예산, 매핑, 확인

**(a) 예산 묻기.** 자유 입력보다 AskQuestion을 우선하세요. 다음 세 가지 선택지를 정확히 이 라벨로 제시하고, 규칙에 기록된 예산이 있으면 현재 예산을 명시하세요. 규칙이 없다면 `large`가 스킬 기본값과 일치한다고 알리세요.

- `large — xhigh reasoning`
- `medium — high reasoning`
- `small — medium reasoning`

**(b) 적용하기.** 스킬 기본값으로 작업 표를 만들고, 다시 실행하는 경우 패밀리, 목록, 별칭(`inherit-parent`, `auto`)으로 바꿔 둔 역할은 그대로 유지하세요. 패밀리는 **arena** 스킬의 Phase A가 정의한 것이므로, Fable은 독자적인 패밀리입니다. 각 역할에는 목표 effort가 있으며, 이는 기본값의 effort를 예산만큼 이동한 것입니다. `large`는 유지하고, `medium`은 한 단계, `small`은 두 단계 낮추며, 사다리는 `xhigh` > `high` > `medium` > `low`입니다. `xhigh`보다 높게 실행되는 역할은 없고, 사다리 맨 아래의 목표는 그대로 있습니다. 대부분의 기본값이 `xhigh`에 있으며, 각 예산 라벨은 그 값이 어디에 도달하는지를 나타냅니다. 패널 항목을 포함해 역할 안의 모든 실제 슬러그의 effort 토큰을 그 역할의 목표로 설정하세요. effort 토큰은 마지막 토큰이거나, 끝에 `fast`가 있으면 그 앞의 토큰입니다. 결과가 감지된 슬러그가 아니라면, 같은 패밀리의 감지된 슬러그 중 목표 이하에서 가장 높은 effort의 것을 쓰고, 그것도 없으면 그 역할을 선택이 필요한 것으로 표시하세요. `inherit-parent`와 `auto`는 바뀌지 않습니다. 따라서 `medium`은 `claude-opus-5-5-xhigh-fast`를 `claude-opus-5-5-high-fast`로, `claude-opus-5-5-high-fast`를 `claude-opus-5-5-medium-fast`로 바꾸고, `small`은 각각 `claude-opus-5-5-medium-fast`와 `claude-opus-5-5-low-fast`로 바꿉니다. Opus 5.5는 항상 `-fast` 슬러그로 실행되므로 모든 Opus 5.5 값은 `-fast`로 끝납니다. Fable 5.2와 Gemini에는 fast 슬러그가 없으므로 절대 쓰지 마세요. Gemini 4 Neon 슬러그는 `low`부터 `xhigh`까지이며 `max`나 `fast` 슬러그가 없으므로, 그 자리는 최상위 슬러그인 `gemini-4-neon-xhigh`로 실행됩니다. 패널 역할의 Gemini 4 Neon 항목은 `xhigh`를 예산만큼 이동한 자신의 목표를 따르므로, `large`는 `gemini-4-neon-xhigh`를 유지하고, `medium`은 `gemini-4-neon-high`, `small`은 `gemini-4-neon-medium`을 씁니다.

**(c) 역할을 보여 주고 확인받기.** 모든 역할을 모델과 함께 보여 주고, 감지된 집합에 없는 실제 슬러그는 선택이 필요한 것으로 표시하세요. 2단계에서 삭제한 줄도 각각 나열하세요. 그대로 수락할지 특정 역할을 바꿀지 물으세요. 선택지로는 `xhigh` 이하의 감지된 모델과, `inherit-parent` 및 `auto`(둘 다 이 역할이 부모 채팅 모델에서 실행된다는 뜻이며, Auto 사용자가 Auto에 머무는 방법입니다)를 제시하세요. 자유 입력보다 AskQuestion을 우선하세요. 패널 역할(arena runners, interrogate reviewers)의 값은 목록이며, 별칭 항목을 포함해 항목마다 보조 에이전트 하나가 실행되므로 목록의 길이가 개수를 정합니다. `arena cross-judge pool`도 목록이지만 Arena는 판정자를 하나만 실행합니다. 부모와 다른 벤더의 값만 목록 순서대로 시도하므로, 선호도 순으로 정렬하세요. Fable과 다른 Claude 모델은 같은 벤더입니다. `inherit-parent`나 `auto` 값은 판정하지 않습니다. `swarm workers`는 경주나 비교가 팔(arm)마다 다른 모델을 지정하지 않는 한 모든 워커의 기본 모델입니다.

### 4. 검증

작성하는 모든 실제 슬러그는 감지된 집합에 있어야 하며 `xhigh` 이하여야 합니다. `inherit-parent`와 `auto`는 항상 통과합니다. 선택한 실제 슬러그를 사용할 수 없다면 멈추고 다시 물으세요.

### 5. 규칙 작성

`alwaysApply: true`, `# defaults: 3` 줄, 선택한 라벨과 그 라벨이 가리키는 effort를 담은 `# budget` 줄, 그리고 poteto-mode가 쓰는 것과 같은 라벨로 역할당 한 줄을 넣어 `~/.cursor/rules/pstack-models.mdc`를 작성하세요. 다시 실행해도 멱등(idempotent)이 되도록 파일 전체를 덮어쓰세요. 형태는 다음과 같습니다.

```
---
description: pstack per-role model choices (overrides skill defaults)
alwaysApply: true
---
# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# `inherit-parent` or `auto` as a value: the role runs on the parent chat model (omit Task `model` and spawn `generalPurpose`). Alias entries in a panel list still count toward its fan-out.
# defaults: 3
# budget: large (xhigh)
feature, refactoring: claude-opus-5-5-xhigh-fast
bug-fix: claude-opus-5-5-xhigh-fast
perf-issue: claude-opus-5-5-xhigh-fast
hillclimb: claude-opus-5-5-xhigh-fast
judgment and prose: claude-opus-5-5-xhigh-fast
arena runners: claude-fable-5-2-high, claude-opus-5-5-high-fast, gemini-4-neon-xhigh
arena cross-judge pool: claude-opus-5-5-high-fast, gemini-4-neon-xhigh
swarm workers: claude-opus-5-5-high-fast
interrogate reviewers: claude-fable-5-2-high, claude-opus-5-5-high-fast, gemini-4-neon-xhigh
```

### 6. 확인

규칙이 작성되었으며 새 세션에 적용된다고 사용자에게 알리세요. 이 스킬을 다시 실행하면 갱신됩니다.

### 7. 검증 스킬 제안 (선택 사항)

프로젝트에 증명을 위해 실제 앱을 구동할 방법(`verify-*` 스킬 또는 기존 하네스)이 있는지 확인하세요. 없다면 한 번만 제안하세요. "프로젝트 로컬 검증 스킬을 만들까요? 에이전트가 사용자처럼 앱을 구동해 변경이 동작함을 증명할 수 있게 됩니다. /create-verification-skill로 생성할 수 있습니다." 사용자가 수락하면 `/create-verification-skill`을 호출하세요(pstack이 설치된 곳, 즉 워크스페이스, 사용자, 플러그인 중 어디서든 해석됩니다). 거절하면 더 권하지 말고 넘어가세요.

### 8. 형식 검증 스킬 제안 (선택 사항)

프로젝트에 이미 형식 검증 스킬(코드에 대해 모델 검사기, 증명, 또는 다른 검증기를 실행하는 프로젝트 스킬)이 있는지 확인하세요. 없다면 한 번만 제안하세요. "형식 검증 스킬을 만들까요? 에이전트가 테스트가 닿는 경우만이 아니라 범위 안의 모든 경우에서 코드의 핵심 속성이 성립함을 증명할 수 있게 됩니다. /create-formal-verification-skill로 생성할 수 있습니다." 사용자가 수락하면 `/create-formal-verification-skill`을 호출하세요(pstack이 설치된 곳, 즉 워크스페이스, 사용자, 플러그인 중 어디서든 해석됩니다). 거절하면 더 권하지 말고 넘어가세요.
