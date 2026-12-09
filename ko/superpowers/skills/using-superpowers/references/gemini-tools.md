# Gemini CLI 도구 대응표

스킬은 행동("보조 에이전트를 디스패치한다", "할 일을 만든다", "파일을 읽는다")으로 말합니다. Gemini CLI에서 이 행동들은 아래 도구로 해석됩니다.

| 스킬이 요청하는 행동 | Gemini CLI 대응 |
|----------------------|----------------------|
| 파일 읽기 | `read_file` |
| 여러 파일을 한 번에 읽기 | `read_many_files` |
| 새 파일 만들기 | `write_file` |
| 파일 편집하기 | `replace` |
| 셸 명령 실행 | `run_shell_command` |
| 파일 내용 검색 | `grep_search` |
| 이름으로 파일 찾기 | `glob` |
| 파일과 하위 디렉터리 나열 | `list_directory` |
| URL 가져오기 | `web_fetch` |
| 웹 검색 | `google_web_search` |
| 스킬 호출 | `activate_skill` |
| 보조 에이전트 디스패치 (`Subagent (general-purpose):` 템플릿) | `agent_name: "generalist"`를 지정한 `invoke_agent` (`@generalist` 채팅 구문으로도 호출 가능 — [Subagent support](#subagent-support) 참고) |
| 여러 병렬 디스패치 | 같은 응답 안의 여러 `invoke_agent` 호출 |
| 작업 추적 ("할 일 만들기", "완료로 표시") | `write_todos` (상태: pending, in_progress, completed, cancelled, blocked) |

## 지침 파일

스킬이 "지침 파일"을 언급하면, Gemini CLI에서 그것은 **`GEMINI.md`**입니다. Gemini CLI는 `GEMINI.md`를 계층적으로 불러옵니다. 전역은 `~/.gemini/GEMINI.md`, 프로젝트 수준 파일은 작업 공간 디렉터리와 그 상위 디렉터리에서, 하위 디렉터리의 `GEMINI.md` 파일은 도구가 그 디렉터리의 파일에 접근할 때 불러옵니다.

## 개인 스킬 디렉터리

사용자 수준 스킬은 **`~/.gemini/skills/`**에 있으며, **`~/.agents/skills/`**가 런타임 간 별칭입니다(Codex, Copilot CLI와 공유). 같은 범위에 두 디렉터리가 모두 있으면 `.agents/skills/`가 우선합니다. 각 스킬은 `SKILL.md`(`name`과 `description` 머리말 포함)를 담은 하위 디렉터리입니다.

## 보조 에이전트 지원

Gemini CLI는 `agent_name`과 `prompt` 매개변수를 받는 `invoke_agent` 도구로 보조 에이전트를 디스패치합니다. 같은 디스패치가 채팅 구문 단축형으로도 제공됩니다. `@generalist <prompt>`를 입력하는 것은 `agent_name: "generalist"`로 `invoke_agent`를 호출하는 것과 같습니다. 내장 에이전트 이름에는 `generalist`, `cli_help`, `codebase_investigator`, 그리고 (브라우저 도구를 켠 경우) `browser_agent`가 있습니다.

스킬은 `Subagent (general-purpose):`로 디스패치하며 프롬프트 템플릿 파일(예: `superpowers:subagent-driven-development`의 `./implementer-prompt.md`)을 참조하거나 인라인 프롬프트를 제공합니다. Gemini CLI에서는 다음과 같습니다.

| 스킬의 디스패치 형태 | Gemini CLI 대응 |
|---------------------|----------------------|
| `*-prompt.md` 템플릿을 참조 (implementer, task-reviewer, code-reviewer 등) | 템플릿을 채운 뒤, `agent_name: "generalist"`와 채워진 프롬프트로 `invoke_agent` |
| `superpowers:requesting-code-review`의 `./code-reviewer.md`를 참조 | `agent_name: "generalist"`와 채워진 검토 템플릿으로 `invoke_agent` |
| 인라인 프롬프트 (참조하는 템플릿 없음) | `agent_name: "generalist"`와 당신의 인라인 프롬프트로 `invoke_agent` |

### 프롬프트 채우기

스킬은 `{WHAT_WAS_IMPLEMENTED}`나 `[FULL TEXT of task]` 같은 자리표시자가 있는 프롬프트 템플릿을 제공합니다. 완성된 프롬프트를 `invoke_agent`에 넘기기 전에 모든 자리표시자를 채우세요. 프롬프트 템플릿 자체가 에이전트의 역할, 검토 기준, 기대하는 출력 형식을 담고 있으며, 보조 에이전트는 이를 따릅니다.

### 병렬 디스패치

Gemini CLI는 보조 에이전트의 병렬 디스패치를 지원합니다. 같은 응답 안에서 `invoke_agent`를 여러 번 호출하거나(또는 한 프롬프트에서 `@generalist`를 여러 번 호출해) 독립적인 보조 에이전트 작업을 병렬로 실행하세요. 의존적인 작업은 순차로 유지하되, 더 단순한 기록을 유지하려고 독립적인 보조 에이전트 작업을 직렬화하지는 마세요.

## Gemini CLI의 추가 도구

다음 도구는 Gemini CLI에만 있습니다.

| 도구 | 용도 |
|------|---------|
| `save_memory` (레거시) | `experimental.memoryV2 = false`일 때 세션 간에 사실을 유지 |
| `get_internal_docs` | Gemini CLI에 포함된 문서를 조회 |
| `ask_user` | 사용자에게 구조화된 질문을 제시 (텍스트 / 단일 선택 / 다중 선택) |
| `enter_plan_mode` / `exit_plan_mode` | 읽기 전용 계획 모드로 들어가고 나옴 |
| `update_topic` | 현재 대화의 주제 / 전략적 의도 메타데이터를 갱신 |
| `complete_task` | Gemini 보조 에이전트가 완료되었음을 알리고 결과를 상위 에이전트에 반환 |
| `tracker_create_task`, `tracker_update_task`, `tracker_get_task`, `tracker_list_tasks`, `tracker_add_dependency`, `tracker_visualize` | 의존성과 시각화를 지원하는 풍부한 작업 추적기 |
| `read_mcp_resource`, `list_mcp_resources` | MCP 리소스 접근 |
