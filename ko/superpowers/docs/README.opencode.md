# OpenCode용 Superpowers

[OpenCode.ai](https://opencode.ai)에서 Superpowers를 사용하는 방법을 모두 담은 가이드입니다.

## 설치

OpenCode V2는 2.0.4 이상 버전이 필요합니다.

### OpenCode V1

기존 V1 플러그인 설정을 사용합니다.

```json
{
  "plugin": ["superpowers@git+https://github.com/obra/superpowers.git"]
}
```

### OpenCode V2 (2.0.4 이상)

V2 플러그인 설정을 사용합니다.

```json
{
  "plugins": ["superpowers@git+https://github.com/obra/superpowers.git"]
}
```

V2를 로컬에 설치하려면 `index.js`가 들어 있는 저장소 디렉터리를 설정합니다. OpenCode 2.0.4와 2.0.7은 JavaScript 파일을 직접 가리키는 경로를 설정하면 거부합니다. 탐색으로 발견된 플러그인 심볼릭 링크는 계속 지원됩니다.

OpenCode를 다시 시작합니다. V2는 `opencode` 명령을 쓰며, `opencode2`가 별칭으로 있을 수도 있습니다. 플러그인은 OpenCode의 플러그인 관리자를 통해 설치되고 모든 스킬을 등록합니다.

다음과 같이 물어서 확인합니다: "Tell me about your superpowers"

### 예전 심볼릭 링크 방식 설치(V1)에서 옮겨 오기

이전에 `git clone`과 심볼릭 링크로 superpowers를 설치했다면 예전 설정을 제거합니다.

```bash
# Remove old symlinks
rm -f ~/.config/opencode/plugins/superpowers.js
rm -rf ~/.config/opencode/skills/superpowers

# Optionally remove the cloned repo
rm -rf ~/.config/opencode/superpowers

# Remove skills.paths from opencode.json if you added one for superpowers
```

그런 다음 위의 설치 단계를 따릅니다.

## 사용법

### 스킬 찾기

OpenCode의 기본 `skill` 도구로 사용 가능한 스킬을 모두 나열합니다.

```
use skill tool to list skills
```

### 스킬 불러오기

```
use skill tool to load brainstorming
```

### 개인 스킬

`~/.config/opencode/skills/`에 나만의 스킬을 만듭니다.

```bash
mkdir -p ~/.config/opencode/skills/my-skill
```

`~/.config/opencode/skills/my-skill/SKILL.md`를 만듭니다.

```markdown
---
name: my-skill
description: Use when [condition] - [what it does]
---

# My Skill

[Your skill content here]
```

### 프로젝트 스킬

프로젝트 안의 `.opencode/skills/`에 프로젝트 전용 스킬을 만듭니다.

**V2 스킬 우선순위:** 프로젝트 스킬 > 개인 스킬 > Superpowers 스킬. 테스트한 V1 1.18.31에서는 개인 스킬이나 프로젝트 스킬의 이름이 같으면 번들된 Superpowers 스킬이 우선하므로, 개인 스킬과 프로젝트 스킬에는 서로 다른 이름을 쓰세요. 이 동작은 마이그레이션으로 바뀌지 않습니다.

## 업데이트

OpenCode는 git 기반 패키지 명세로 Superpowers를 설치합니다. 일부 OpenCode와 Bun 버전은 해석된 git 의존성을 잠금 파일이나 캐시에 고정하므로, 다시 시작해도 최신 Superpowers 커밋이 반영되지 않을 수 있습니다. 업데이트가 나타나지 않으면 OpenCode의 패키지 캐시를 지우거나 플러그인을 다시 설치하세요.

특정 버전으로 고정하려면 명세에 태그나 커밋을 추가합니다(V1의 `plugin` 키와 V2의 `plugins` 키 모두 같은 형식입니다).

```json
{
  "plugin": ["superpowers@git+https://github.com/obra/superpowers.git#v7.0.2"]
}
```

V2에서는 `v6.4.1` 이상으로 고정하세요. `v6.3.0` 이하 릴리스는 V1에서만 로드됩니다.

## 작동 방식

플러그인은 호스트 종류별 API를 사용해 두 가지 일을 합니다.

1. **스킬 디렉터리를 등록**해, 심볼릭 링크나 수동 설정 없이 OpenCode가 모든 superpowers 스킬을 찾게 합니다.
    - **V1:** `config` 훅으로 `config.skills.paths`에 주입합니다.
    - **V2:** `ctx.skill.transform()`을 쓰는 `setup()` 함수로 등록합니다(V2 고유 API이며 런타임에서 활성임을 확인했습니다).
2. **부트스트랩 컨텍스트를 주입**하며, 호스트 종류별 도구 매핑을 함께 넣습니다. V1 세션은 아래의 V1 도구 이름을, V2 세션은 V2 이름을 받습니다.
    - **V1:** `experimental.chat.messages.transform` 훅으로 주입합니다.
    - **V2:** `context`, `compaction`, `generate`에 대한 `ctx.session.hook()`으로 주입합니다. V2의 대응 방식이며 런타임에서 활성임을 확인했습니다. 세 곳 모두에 등록하면 압축(compaction) 요청도 일반 턴과 같은 캐시된 프롬프트 접두부를 유지합니다.

컨트롤러 세션은 임시 모델 컨텍스트로 using-superpowers 부트스트랩을 받습니다. 위임된 하위 세션은 기본 스킬에는 접근할 수 있지만 컨트롤러 부트스트랩은 받지 않습니다. 부모 세션이 없는 수동 포크는 컨트롤러로 동작합니다. V2 기본 압축이 이전 사용자 메시지를 유지하는 경우(기본 `compaction.keep.tokens` 예산), 부트스트랩은 압축하지 않은 세션처럼 체크포인트 앞에 있는 첫 번째 유지된 사용자 메시지에 들어갑니다. 압축이 사용자 메시지를 모두 제거하면 플러그인이 체크포인트 뒤에 임시 부트스트랩 메시지를 덧붙입니다. 어느 쪽이든 저장된 기록은 바뀌지 않습니다.

세션 조회가 실패하면 플러그인은 그 요청에 부트스트랩을 유지하고 다음 요청에서 다시 시도합니다. 실패한 조회는 컨트롤러 판정으로 캐시되지 않습니다.

### 도구 매핑

스킬은 특정 런타임의 도구 이름을 쓰지 않고 동작으로 말합니다. 부트스트랩이 그 동작을 사용 중인 OpenCode 종류가 실제로 제공하는 도구에 매핑합니다.

**V1 (`opencode` 1.x):**

- "Create a todo" / "mark complete in todo list" → `todowrite`
- `Subagent (general-purpose):` 템플릿 → `subagent_type: "general"`(코드베이스 탐색에는 `"explore"`)을 쓰는 OpenCode의 `task` 도구
- "Invoke a skill" → 접두어 없는 스킬 이름을 쓰는 OpenCode의 기본 `skill` 도구(`superpowers:brainstorming` → `name: "brainstorming"`)
- "Read a file" → `read`
- "Create a file" / "edit a file" / "delete a file" → `apply_patch`
- "Run a shell command" → `bash`
- "Search file contents" / "find files by name" → `grep`, `glob`
- "Fetch a URL" → `webfetch`

**V2 (`opencode` 2.0.4 이상, `opencode2`가 별칭으로 있을 수 있음):**

- "Create a todo" → V2에는 어떤 종류의 할 일 도구도 없습니다. 매핑은 모델에게 대신 마크다운 파일(또는 하네스의 계획 기능)에 계획을 기록하라고 알려 줍니다.
- `Subagent (general-purpose):` 템플릿 → `agent: "general"`(또는 `"explore"`)을 쓰는 OpenCode의 `subagent` 도구. 이전 보조 에이전트를 이어 가려면 `sessionID`를 넘깁니다.
- "Invoke a skill" → 접두어 없는 스킬 id를 쓰는 OpenCode의 기본 `skill` 도구(`superpowers:brainstorming` → `id: "brainstorming"`)
- "Read a file" → `read`
- "Create, edit, or delete files" → 가능하면 `patchText`와 함께 `patch`를 씁니다. 그렇지 않으면 파일을 만들거나 덮어쓸 때 `write`, 부분 수정에 `edit`, 삭제에 `shell`을 씁니다.
- "Run a shell command" → `shell`(`command`, `workdir`, `timeout`, `background`)
- "Search file contents" / "find files by name" → `grep`, `glob`
- "Fetch a URL" → `webfetch`
- "Search the web" → `websearch`

요약하면 V2는 `task` → `subagent`(에이전트 이름이 `subagent_type`에서 `agent`로 옮겨 갔고, 이어 가기는 `sessionID`로 다시 호출해서 합니다), `apply_patch` → `patch`, `bash` → `shell`로 이름을 바꿨고 할 일 도구는 완전히 없앴습니다. 쓸 수 있는 변경 도구는 선택한 모델에 따라 다릅니다. `patch`는 선택된 GPT 모델 ID에서 쓸 수 있고, 다른 모델은 `write`와 `edit`를 씁니다.

(V1 목록은 설치된 OpenCode 1.18.x CLI의 도구 목록으로 확인했고, V2 목록은 OpenCode 2.0.4와 2.0.7 호스트 계약으로 확인했습니다.)

## 문제 해결

### 플러그인이 로드되지 않을 때

**V1:** OpenCode 로그를 확인합니다.

```
opencode run --print-logs "hello" 2>&1 | grep -i superpowers
```

**V2:** 플러그인은 백그라운드 서버에서 로드되며, `--print-logs`는 `--standalone`일 때만 이 서버의 로그를 보여 줍니다.

```
opencode run --standalone --print-logs "hello" 2>&1 | grep -i superpowers
```

또는 `~/.local/share/opencode/log/opencode.log`를 열어 `role=server`로 걸러서 봅니다.

`opencode.json`의 플러그인 경로가 올바른지, 최신 버전의 OpenCode를 쓰고 있는지도 확인하세요.

### Windows 설치 문제

일부 Windows용 OpenCode 빌드에는 git 기반 플러그인 명세에 대한 업스트림 설치 프로그램 문제가 있습니다. `git+https` URL의 캐시 경로 문제, 일반 터미널에서는 `git.exe`가 잘 되는데 Bun이 찾지 못하는 문제 등입니다. OpenCode가 플러그인을 설치하지 못하면 시스템 npm으로 설치하고 OpenCode가 로컬 패키지를 가리키게 해 보세요.

```powershell
npm install superpowers@git+https://github.com/obra/superpowers.git --prefix "$HOME\.config\opencode"
```

그런 다음 사용 중인 OpenCode 버전에 맞게 `opencode.json`에 설치된 패키지의 절대 경로를 씁니다. OpenCode는 `~`를 확장하지 않습니다. `~/...` 항목은 로컬 디렉터리가 아니라 패키지 이름으로 취급됩니다.

**V1:**

```json
{
  "plugin": ["C:\\Users\\<you>\\.config\\opencode\\node_modules\\superpowers"]
}
```

**V2 (2.0.4 이상):**

```json
{
  "plugins": ["C:\\Users\\<you>\\.config\\opencode\\node_modules\\superpowers"]
}
```

### 스킬을 찾을 수 없을 때

1. OpenCode의 `skill` 도구로 사용 가능한 스킬을 나열합니다.
2. 플러그인이 로드되고 있는지 확인합니다(위 참고).
3. 각 스킬에는 올바른 YAML 머리말이 있는 `SKILL.md` 파일이 필요합니다.

### 부트스트랩이 나타나지 않을 때

- **V1:** 사용 중인 OpenCode 버전이 `experimental.chat.messages.transform` 훅을 지원하는지 확인합니다. 설정을 바꾼 뒤에는 OpenCode를 다시 시작합니다.
- **V2:** 플러그인은 부트스트랩 주입에 `context`, `compaction`, `generate`에 대한 `ctx.session.hook()`을 씁니다. `opencode api get /api/plugin`으로 플러그인이 로드되었는지 확인합니다. 설정을 바꾼 뒤에는 `opencode service restart`로 다시 시작합니다. `opencode2` 명령이 별칭으로 있을 수 있습니다.

## 도움 받기

- 이슈 보고: https://github.com/obra/superpowers/issues
- 기본 문서: https://github.com/obra/superpowers
- OpenCode V2 문서: https://opencode.ai/v2/docs/
- OpenCode V1 문서: https://opencode.ai/docs/
