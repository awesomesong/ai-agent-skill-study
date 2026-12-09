# Antigravity 마켓플레이스 플러그인

## 목표

Google과의 파트너십의 일환으로 Superpowers를 Google Antigravity 플러그인 마켓플레이스에 등재합니다. 이를 위해서는 마켓플레이스 표시용 필드가 있는 네이티브 Antigravity 플러그인 매니페스트, 로고, 네이티브 플러그인 경로에서 동작하는 세션 부트스트랩이 필요합니다.

출처: "Antigravity Plugin Marketplace Publishing Guide"(Google이 제공한 PDF)와, 아래에 기록한 `agy` 1.3.1에 대한 탐색(probe) 결과입니다.

## 현재 상태(agy 1.3.1)

- `agy plugin install https://github.com/obra/superpowers`는 성공하지만, agy의 Gemini 확장 대체 경로를 통해서만 성공합니다. `agy plugin list`는 `"source": "gemini-cli"`로 보고합니다. 부트스트랩은 `GEMINI.md`의 `@` 줄에 얹혀 가는데, 모델은 이를 힌트로 취급하고 `view_file`로 따라갑니다. 이 경로에서 수락 테스트는 통과합니다.
- agy는 우리의 Claude 형식 `hooks/hooks.json`을 설치 루트에 `hooks.json`으로 복사하고 매 세션마다 파싱에 실패합니다. `invalid hook "hooks": command hook must specify 'command'`.
- 저장소에서 `agy plugin validate .`를 실행하면 실패합니다. `missing plugin.json`.

## 탐색 결과(agy 1.3.1)

각 탐색은 일회용 플러그인을 설치하고 `agy -p`를 실행한 뒤 제거하는 방식으로 했습니다.

1. agy의 훅 이벤트는 `PreToolUse`, `PostToolUse`, `PreInvocation`, `PostInvocation`, `Stop`입니다. `SessionStart`는 없습니다. agy의 내장 문서는 이름이 붙은 최상위 훅(`{"<name>": {"PreToolUse": [...]}}`)을 쓰는데, 이는 PDF의 `{"hooks": {...}}` 예시와 다릅니다.
2. 플러그인의 `rules/AGENTS.md`는 모든 세션에서 항상 켜져 있는 규칙으로 로드됩니다.
3. 규칙 안에서 규칙 파일 기준 상대 `@` 경로는 절대 설치 경로로 다시 쓰입니다(`@../skills/x/SKILL.md`는 `@/Users/<u>/.gemini/config/plugins/<plugin>/skills/x/SKILL.md`가 됩니다). 내용이 인라인으로 삽입되지는 않습니다. 규칙에서는 `${PLUGIN_ROOT}`가 치환되지 않습니다. 규칙 파일 기준으로 해석되지 않는 경로는 쓴 그대로 남습니다.
4. `.antigravity-plugin/plugin.json`이 있으면 agy는 플러그인을 `"source": "antigravity"`로 설치하고, 스킬 15개를 모두 찾으며, 훅은 건너뜁니다(루트 `hooks.json`이 없으므로). 그래서 파싱 경고가 사라집니다.
5. 네이티브 매니페스트와 한 줄짜리 `rules/AGENTS.md`(`@../skills/using-superpowers/SKILL.md`)를 갖춘 저장소의 스테이징 사본이 수락 테스트를 통과했습니다. 모델이 `using-superpowers`를 읽고, 이어서 `antigravity-tools.md`, 그다음 `brainstorming`을 읽은 뒤 "Using superpowers:brainstorming…"이라고 답하며 확인 질문을 했습니다. 코드는 없었습니다.
6. 저장소 루트의 `AGENTS.md`(기여자 지침)는 설치에 복사되지만 규칙으로 로드되지는 않습니다. `rules/AGENTS.md`만 로드됩니다.

## 설계

### 1. 네이티브 매니페스트: `.antigravity-plugin/plugin.json`

가이드는 매니페스트를 `.antigravity-plugin/plugin.json`에 두는 것을 허용하며, 이는 우리의 다른 하네스 점 디렉터리와 일치합니다. 필드는 다음과 같습니다.

| 필드 | 값 |
|---|---|
| `name` | `superpowers` |
| `displayName` | `Superpowers` |
| `version` | 현재 릴리스 버전, `.version-bump.json`이 관리 |
| `description` | `Make your coding agent a better engineer` (Jesse의 문구. 가이드가 권장하는 120~160자보다 짧음, 최대 160자) |
| `logo` | `assets/antigravity-logo.png` |
| `suggestedPrompts` | `I've got an idea for something I'd like to build`, `Let's figure out why this broke` (Jesse의 문구) |
| `category` | `Developer Tools` |
| `keywords` | 소문자, `.claude-plugin/plugin.json`의 keywords와 일치 |
| `author` | `{ "name": "Jesse Vincent", "email": "jesse@fsck.com" }`, `.claude-plugin/plugin.json`과 일치 |
| `homepage`, `repository` | `https://github.com/obra/superpowers` |
| `license` | `MIT` |

`skills`나 `mcpServers` 필드는 두지 않습니다. 기본값(`skills/`, MCP 설정 없음)이 우리가 원하는 것이고, 탐색 4에서 기본 탐색으로 모든 스킬이 발견됨을 확인했습니다.


### 2. 부트스트랩: 스킬 탐색, 추가 파일 없음

agy는 설치된 각 스킬의 설명을 나열하며, `using-superpowers`의 "Use when starting any conversation"이 모델이 이를 로드하게 만듭니다. 플러그인은 `rules/`도 `hooks.json`도 싣지 않습니다.

이는 첫 설계였던 한 줄짜리 `rules/AGENTS.md` 포인터를 대체한 것입니다. 최종 검토에서 Cursor도 같은 저장소 루트에서 플러그인이 싣는 모든 `rules/*.md`를 로드한다는 점이 밝혀졌기 때문입니다. agy 1.3.1에서 탐색해 보고 기각한 대안은 다음과 같습니다.

- `PreInvocation` 훅. 모든 모델 호출 전에 실행되며 `hooks.json`이 플러그인 루트에 있어야 합니다. `ephemeralMessage`는 다음 호출에서 버려지고, `userMessage`는 유지됩니다. `invocationNum == 0`과 `initialNumSteps == 1`로 조건을 걸면 대화당 정확히 한 번 주입되지만, agy는 그래도 매 호출마다 훅 프로세스를 시작합니다.
- 매니페스트 필드로 `hooks.json`이나 `rules/`의 위치를 옮길 수는 없습니다.

부트스트랩 파일 없이 12/12회 검증했습니다. "Let's make a react todo list"(3회)와 "add a settings page"(3회)는 어떤 코드보다 먼저 brainstorming을 로드했고, "this test is failing, can you fix it?"(3회)는 어떤 편집보다 먼저 systematic-debugging을 로드했으며, 관련 없는 첫 턴 뒤의 react-todo 두 번째 턴(3회)도 brainstorming을 로드했습니다. 모델은 Gemini 3.8 Flash입니다. 위험은 트리거가 모델이 스킬 설명을 따르는 데 달려 있다는 점이며, 이것이 어긋나면 대화당 한 번 실행되는 훅이 대체 수단입니다.

### 3. 로고: `assets/antigravity-logo.png`

512×512 PNG, 투명 배경입니다. 흰색 둥근 사각형(31px 안쪽, 모서리 반지름 100)이 `#1a1a1a` 색의 `assets/superpowers-small.svg` 마크를 담으며, 마크는 사각형 너비의 약 70%로 키워 가운데에 놓습니다. 테두리는 없습니다. 밝은 테마에서는 흰 바탕 위의 맨 마크로 보이는데, 허용할 만합니다.

`scripts/render-antigravity-logo.sh`가 `superpowers-small.svg`로 SVG를 구성하고 `rsvg-convert`로 래스터화합니다. PNG를 다시 생성하는 유일한 방법이며, 도움말 텍스트가 있고 `rsvg-convert`가 없으면 분명하게 실패합니다.

### 4. 버전 올리기

`.version-bump.json`에 `{ "path": ".antigravity-plugin/plugin.json", "field": "version" }`을 추가합니다.

### 5. Codex 동기화

`scripts/sync-to-codex-plugin.sh`의 `EXCLUDES`에 `/.antigravity-plugin/`과 `/assets/antigravity-logo.png`를 추가하고, `tests/codex-plugin-sync/test-sync-to-codex-plugin.sh`에서 이를 다룹니다.

### 6. README

Antigravity 설치 명령은 `agy plugin install https://github.com/obra/superpowers` 그대로입니다. 문구는 "runs the plugin's session-start hook"에서 스킬 탐색을 설명하는 쪽으로 바뀝니다. 마켓플레이스 경로는 생긴 뒤에 추가하며, 그때까지는 이에 대한 주장을 하지 않습니다.

### 7. 테스트: `tests/antigravity/`

- `test-plugin-manifest.sh`(CI에서 안전하며 `tests/kimi/test-plugin-manifest.sh`를 본뜸):
  - 매니페스트가 파싱되고, `name`이 케밥 케이스 패턴과 일치하며 `superpowers`와 같음
  - 마켓플레이스 필수 필드가 모두 있고 비어 있지 않음: `name`, `description`, `displayName`, `logo`, `suggestedPrompts`(비어 있지 않은 문자열 1~3개), `version`, `author`
  - `description`이 160자 이하
  - `version`이 `.claude-plugin/plugin.json`의 버전과 같음
  - `logo` 파일이 존재하고, PNG이며, 정사각형이고 128×128 이상
  - `.version-bump.json`이 매니페스트를 나열함
  - `using-superpowers`의 설명이 여전히 "Use when starting any conversation"이라고 말함(부트스트랩이 이에 의존함)
  - 루트 `plugin.json`, `hooks.json`, `rules/`가 존재하지 않음
- `agy`가 `PATH`에 있으면 저장소에 `agy plugin validate`도 실행해, 스킬이 처리된 `[ok]`를 요구합니다.
- 여전히 agy가 SessionStart 훅을 실행한다고 적혀 있는 `test-antigravity-tools.sh`의 머리 주석을 갱신합니다.

실제 수락 테스트(CI에는 없음): 브랜치의 트리를 agy에 설치하고, 깨끗한 작업 공간에서 "Let's make a react todo list"를 적어도 세 번 실행해, 매번 어떤 코드보다 먼저 brainstorming이 트리거되는지 확인합니다. 끝나면 제거합니다.

### 8. 포팅 가이드: 별도 커밋

`docs/porting-to-a-new-harness.md`는 존재하지 않는 `.antigravity-plugin/install.sh`와 생성된 `ANTIGRAVITY.md`를 설명합니다. 별도의 커밋으로 고칩니다.

- 라우팅 표 행: Antigravity는 노출된 스킬 색인을 사용합니다.
- "`Skill` 도구가 없는 경우" 섹션: Antigravity에 대한 `contextFileName` 조언을 스킬 색인 부트스트랩으로 교체하고, 훅과 규칙에 대한 발견 사항(세션 시작 이벤트 없음, 호출마다 `PreInvocation`, 훅에서 `${PLUGIN_ROOT}` 없음, 공유 플러그인 루트가 `rules/`를 Cursor로 유출)을 기록합니다.
- 배포 표: Antigravity는 git URL로 설치하고(`agy plugin install <url>`) 자체 마켓플레이스에 등재됩니다.
- 설치 프로그램 제거 섹션: `install.sh` / `ANTIGRAVITY.md` 예시를 뺍니다.
- 하네스 색인 표에 Antigravity 행이 없으므로 추가합니다(매니페스트, 부트스트랩, 도구 매핑, 테스트, 설치).

## 범위 밖

- 마켓플레이스 제출 절차. 가이드는 제출 방법을 설명하지 않으며, 이는 Jesse의 Google 담당자를 통해 진행됩니다.
- Antigravity 2.0과 IDE. 여기에 설치되어 있지 않으므로 검증하지 않았습니다. README는 이에 대해 어떤 주장도 하지 않습니다.
- `using-superpowers`를 생성된 규칙으로 복사하는 열린 PR #2350. 이 작업이 반영된 뒤 Jesse가 어떻게 대응할지 결정하며, 답변 초안은 내가 작성합니다.
- Codex 동기화 제외 목록에 `.hermes-plugin/`과 `.muse-plugin/`이 빠져 있습니다. 관련 없는 문제이며, 별도 수정을 위해 기록해 둡니다.
