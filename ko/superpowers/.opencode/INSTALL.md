# OpenCode에 Superpowers 설치하기

## 사전 요구 사항

- [OpenCode.ai](https://opencode.ai)가 설치되어 있어야 합니다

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

로컬 V2 설치에서는 `index.js`가 들어 있는 저장소 디렉터리를 지정합니다.
OpenCode 2.0.4와 2.0.7은 JavaScript 파일을 직접 가리키는 경로를 거부합니다.
검색으로 찾은 플러그인 심볼릭 링크는 계속 지원됩니다.

OpenCode를 재시작합니다. V2는 `opencode` 명령을 사용하며, `opencode2`가 별칭으로 제공될 수 있습니다.
플러그인은 OpenCode의 플러그인 관리자를 통해 설치되고 모든 스킬을 등록합니다.

다음과 같이 물어서 확인합니다: "Tell me about your superpowers"

OpenCode는 자체 플러그인 설치 방식을 씁니다. Claude Code, Codex 등 다른 하네스도 함께 쓴다면
각각에 Superpowers를 따로 설치해야 합니다.

## 예전 심볼릭 링크 기반 설치에서 마이그레이션하기

예전에 `git clone`과 심볼릭 링크로 superpowers를 설치했다면 이전 설정을 제거합니다.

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

OpenCode의 기본 `skill` 도구를 사용합니다.

```
use skill tool to list skills
use skill tool to load brainstorming
```

## 업데이트

OpenCode는 git 기반 패키지 스펙으로 Superpowers를 설치합니다. 일부 OpenCode와 Bun 버전은
해석된 git 의존성을 락파일이나 캐시에 고정하므로, 재시작해도 최신 Superpowers 커밋이 반영되지 않을 수 있습니다.
업데이트가 나타나지 않으면 OpenCode의 패키지 캐시를 지우거나 플러그인을 다시 설치합니다.

특정 버전으로 고정하려면 스펙에 태그나 커밋을 추가합니다(V1의 `plugin` 키와 V2의 `plugins` 키 모두 같은 형식입니다).

```json
{
  "plugin": ["superpowers@git+https://github.com/obra/superpowers.git#v7.0.2"]
}
```

V2에서는 `v6.4.1` 이상으로 고정해야 합니다. `v6.3.0` 이하 릴리스는 V1에서만 로드됩니다.

## 문제 해결

### 플러그인이 로드되지 않을 때

1. 로그를 확인합니다. V1: `opencode run --print-logs "hello" 2>&1 | grep -i superpowers`.
   V2는 백그라운드 서버에서 플러그인을 로드하므로 `--standalone`을 추가합니다:
   `opencode run --standalone --print-logs "hello" 2>&1 | grep -i superpowers`,
   또는 `~/.local/share/opencode/log/opencode.log`에서 `role=server`로 걸러서 확인합니다.
2. `opencode.json`의 플러그인 줄을 확인합니다
3. 최신 버전의 OpenCode를 쓰고 있는지 확인합니다

### Windows 설치 문제

일부 Windows OpenCode 빌드에는 git 기반 플러그인 스펙에 대한 업스트림 설치 프로그램 문제가 있습니다.
`git+https` URL의 캐시 경로 문제나, 일반 터미널에서는 `git.exe`가 동작하는데도 Bun이 이를 찾지 못하는 문제가 여기에 해당합니다.
OpenCode가 플러그인을 설치하지 못하면 시스템 npm으로 설치하고 OpenCode가 로컬 패키지를 가리키게 해 봅니다.

```powershell
npm install superpowers@git+https://github.com/obra/superpowers.git --prefix "$HOME\.config\opencode"
```

그런 다음 `opencode.json`에 사용 중인 OpenCode 버전에 맞게 설치된 패키지의 절대 경로를 넣습니다.
OpenCode는 `~`를 확장하지 않습니다. `~/...` 항목은 로컬 디렉터리가 아니라 패키지 이름으로 취급됩니다.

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

1. `skill` 도구로 검색된 스킬 목록을 확인합니다
2. 플러그인이 로드되고 있는지 확인합니다(위 내용 참고)

### 도구 매핑

스킬은 동작("할 일 만들기", "보조 에이전트 띄우기", "파일 읽기")으로 서술합니다. 플러그인이 하네스별 매핑을 주입하므로, 사용 중인 OpenCode 버전을 확인합니다.

**V1 (`opencode` 1.x):**

- "Create a todo" / "mark complete in todo list" → `todowrite`
- `Subagent (general-purpose):` 템플릿 → `subagent_type: "general"`(코드베이스 탐색에는 `"explore"`)을 지정한 `task` 도구
- "Invoke a skill" → OpenCode의 기본 `skill` 도구
- "Read a file" → `read`
- "Create a file" / "edit a file" / "delete a file" → `apply_patch`
- "Run a shell command" → `bash`
- "Search file contents" / "find files by name" → `grep`, `glob`
- "Fetch a URL" → `webfetch`

**V2 (`opencode` 2.0.4 이상, `opencode2`가 별칭으로 제공될 수 있음):**

- "Create a todo" → V2에는 할 일 도구가 없으므로 계획을 마크다운 파일에 기록합니다
- `Subagent (general-purpose):` 템플릿 → `agent: "general"`(또는 `"explore"`)을 지정한 `subagent` 도구. 이전 보조 에이전트를 이어 가려면 `sessionID`를 전달합니다
- "Invoke a skill" → OpenCode의 기본 `skill` 도구
- "Read a file" → `read`
- "Create, edit, or delete files" → 가능하면 `patchText`를 쓰는 `patch`를 사용합니다. 아니면 파일 생성이나 덮어쓰기에는 `write`, 부분 수정에는 `edit`, 삭제에는 `shell`을 씁니다
- "Run a shell command" → `shell` (`command`, `workdir`, `timeout`, `background`)
- "Search file contents" / "find files by name" → `grep`, `glob`
- "Fetch a URL" → `webfetch`
- "Search the web" → `websearch`

## 도움 받기

- 이슈 제보: https://github.com/obra/superpowers/issues
- 전체 문서: https://github.com/obra/superpowers/blob/main/docs/README.opencode.md
