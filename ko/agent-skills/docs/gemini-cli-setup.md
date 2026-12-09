# Gemini CLI에서 agent-skills 사용하기

## 설정

### 방법 1: 스킬로 설치(권장)

Gemini CLI에는 `.gemini/skills/`나 `.agents/skills/` 디렉터리의 `SKILL.md` 파일을 자동으로 찾아내는 기본 스킬 시스템이 있습니다. 각 스킬은 작업과 맞을 때 필요에 따라 활성화됩니다.

**저장소에서 설치:**

```bash
gemini skills install https://github.com/addyosmani/agent-skills.git --path skills
```

**또는 로컬 클론에서 설치:**

```bash
git clone https://github.com/addyosmani/agent-skills.git
gemini skills install /path/to/agent-skills/skills/
```

**특정 워크스페이스에만 설치:**

```bash
gemini skills install /path/to/agent-skills/skills/ --scope workspace
```

워크스페이스 범위로 설치한 스킬은 `.gemini/skills/`(또는 `.agents/skills/`)에 들어갑니다. 사용자 수준 스킬은 `~/.gemini/skills/`에 들어갑니다.

설치한 뒤 다음으로 확인합니다.

```
/skills list
```

Gemini CLI는 스킬 이름과 설명을 프롬프트에 자동으로 넣습니다. 맞는 작업을 알아보면 전체 지시를 불러오기 전에 스킬을 활성화해도 되는지 허락을 구합니다.

### 방법 2: GEMINI.md(지속 컨텍스트)

필요할 때 활성화하는 방식이 아니라 항상 불러와 두고 싶은 스킬은 프로젝트의 `GEMINI.md`에 지속 프로젝트 컨텍스트로 추가합니다.

```bash
# Create GEMINI.md with core skills as persistent context
cat /path/to/agent-skills/skills/incremental-implementation/SKILL.md > GEMINI.md
echo -e "\n---\n" >> GEMINI.md
cat /path/to/agent-skills/skills/code-review-and-quality/SKILL.md >> GEMINI.md
```

별도 파일에서 가져오는 방식으로 모듈화할 수도 있습니다.

```markdown
# Project Instructions

@skills/test-driven-development/SKILL.md
@skills/incremental-implementation/SKILL.md
```

불러온 컨텍스트는 `/memory show`로 확인하고, 변경한 뒤에는 `/memory reload`로 새로 고칩니다.

> **스킬과 GEMINI.md:** 스킬은 관련이 있을 때만 활성화되는 온디맨드 전문성이라 컨텍스트 창을 깨끗하게 유지해 줍니다. GEMINI.md는 모든 프롬프트에 불러오는 지속 컨텍스트를 제공합니다. 단계별 워크플로에는 스킬을, 항상 적용할 프로젝트 규칙에는 GEMINI.md를 쓰세요.

## 권장 구성

### 항상 켜 둠(GEMINI.md)

다음을 모든 세션의 지속 컨텍스트로 추가합니다.

- `incremental-implementation` — 작고 검증 가능한 조각으로 만들기
- `code-review-and-quality` — 5축 검토

### 필요할 때만(스킬)

다음은 스킬로 설치해 관련이 있을 때만 활성화되게 합니다.

- `test-driven-development` — 로직을 구현하거나 버그를 고칠 때 활성화
- `spec-driven-development` — 새 프로젝트나 기능을 시작할 때 활성화
- `frontend-ui-engineering` — UI를 만들 때 활성화
- `security-and-hardening` — 보안 검토 중에 활성화
- `performance-optimization` — 성능 작업 중에 활성화

## 고급 설정

### MCP 연동

이 모음의 많은 스킬은 [Model Context Protocol(MCP)](https://modelcontextprotocol.io/) 도구를 활용해 환경과 상호작용합니다. 예를 들면 다음과 같습니다.

- `browser-testing-with-devtools`는 `chrome-devtools` MCP 확장을 사용합니다.
- `performance-optimization`은 성능 관련 MCP 도구의 도움을 받을 수 있습니다.

이를 활성화하려면 Gemini CLI 설정(`~/.gemini/settings.json`, 또는 프로젝트의 `.gemini/settings.json`)의 `mcpServers` 아래에 관련 MCP 서버를 설정합니다.

### 세션 훅

Gemini CLI는 세션 수명 주기 훅을 지원합니다. 이를 이용해 세션을 시작할 때 컨텍스트를 자동으로 넣거나 검증 스크립트를 실행할 수 있습니다.

다른 도구에서의 `agent-skills` 경험을 재현하려면, 사용 가능한 스킬을 알려 주거나 메타 스킬을 불러오는 `SessionStart` 훅을 설정하세요. 이 저장소의 `hooks/session-start.sh`가 그 용도로 만들어진 스크립트입니다. `using-agent-skills` 메타 스킬을 표준 `SessionStart` JSON 봉투로 표준 출력에 내보냅니다.

### 컨텍스트 직접 불러오기

프롬프트에서 `@` 기호로 참조하면 어떤 스킬이든 현재 세션에 직접 불러올 수 있습니다.

```markdown
Use the @skills/test-driven-development/SKILL.md skill to implement this fix.
```

자동 발견을 기다리지 않고 특정 워크플로를 확실히 따르게 하고 싶을 때 유용합니다.

## 슬래시 명령

이 저장소는 `.gemini/commands/` 아래에 슬래시 명령 10개를 제공합니다. 수명 주기 명령 8개와 전문가 감사 `/webperf`, `/a11y`입니다. 프로젝트 루트에서 실행하면 Gemini CLI가 자동으로 찾아냅니다.

| 명령 | 하는 일 |
|---------|--------------|
| `/spec` | 코드를 쓰기 전에 구조화된 명세를 작성 |
| `/constraints` | 프로젝트의 품질 기준을 정의하고 강제 |
| `/planning` | 작업을 작고 검증 가능한 태스크로 쪼갬 |
| `/build` | 다음 태스크를 점진적으로 구현 |
| `/test` | TDD 워크플로 실행 — 레드, 그린, 리팩터링 |
| `/review` | 5축 코드 검토 |
| `/code-simplify` | 동작을 바꾸지 않고 복잡도를 줄임 |
| `/ship` | 병렬 페르소나 팬아웃으로 출시 전 체크리스트 수행 |
| `/webperf` | 브라우저를 대상으로 하는 앱의 Core Web Vitals와 성능 문제를 감사 |
| `/a11y` | 인터페이스의 WCAG 2.2 AA 준수 여부를 감사하고 발견된 위반 사항을 분류 |

각 명령은 해당 스킬을 자동으로 호출하므로 스킬을 직접 불러올 필요가 없습니다.

> **참고:** `/plan`은 Gemini CLI 내부 명령 이름과 충돌하므로 `/plan` 대신 `/planning`을 쓰세요.

## 사용 팁

1. **GEMINI.md보다 스킬을 우선하세요** — 스킬은 필요할 때 활성화되어 컨텍스트 창이 집중된 상태를 유지해 줍니다. 항상 불러와 두고 싶은 스킬만 GEMINI.md에 넣으세요.
2. **스킬 설명이 중요합니다** — 각 SKILL.md의 머리말에는 에이전트가 언제 활성화할지 알려 주는 `description` 필드가 있습니다. 이 저장소의 설명은 스킬이 *무엇을* 하는지와 *언제* 트리거되어야 하는지를 분명히 밝혀, 지원하는 모든 도구(Claude Code, Gemini CLI 등)에서 자동 발견에 맞게 다듬어져 있습니다.
3. **검토에는 에이전트를 쓰세요** — 구조화된 코드 검토를 요청할 때 `agents/code-reviewer.md`의 내용을 복사해 쓰세요.
4. **참고 자료와 함께 쓰세요** — 테스트나 성능처럼 특정 품질 영역을 다룰 때는 `references/`의 체크리스트를 참조하세요.
