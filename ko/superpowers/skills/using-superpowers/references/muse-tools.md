# Muse 도구 매핑

스킬은 동작("보조 에이전트를 디스패치한다", "할 일을 만든다", "파일을 읽는다")으로 말합니다. Muse에서는 이 동작들이 아래 도구로 대응됩니다.

| 스킬이 요청하는 동작 | Muse 대응 |
|----------------------|----------------|
| 파일 읽기 | `read_file` |
| 여러 파일 읽기 | `read_file`(여러 번 호출) 또는 `search` |
| 새 파일 만들기 | `write_file` |
| 파일 편집 | `edit_file` |
| 셸 명령 실행 | `bash` |
| 파일 내용 검색 | `search` |
| 이름으로 파일 찾기 | `glob`을 쓴 `search` |
| URL 가져오기 | `web_fetch` |
| 웹 검색 | `web_search` |
| 스킬 호출 | `skills/<name>/SKILL.md`에 `read_file` 또는 네이티브 스킬 도구 |
| 보조 에이전트 디스패치 (`Subagent (general-purpose):` 템플릿) | 프롬프트를 채운 `subagent_spawn` |
| 작업 추적 ("할 일 만들기", "완료 표시") | `write_todos` 또는 `bash` 작업 파일 |
| 사용자에게 질문 | `request_user_input` |

## 지침 파일

스킬이 "지침 파일"을 언급하면, Muse에서는 프로젝트 루트의 **`CLAUDE.md`** 또는 **`AGENTS.md`**를 뜻합니다. Muse는 설정된 곳에서 이 파일들을 계층적으로 불러옵니다.

## 스킬 호출

Muse는 `muse skills`로 네이티브 스킬을 지원합니다. Superpowers 스킬을 호출하려면 `SKILL.md`를 읽고 지침을 따릅니다. 부트스트랩(`using-superpowers`)은 플러그인 훅을 통해 `SessionStart`에 자동으로 주입되므로, 이미 그것을 따르고 있는 중이며 다시 불러오지 않습니다.

## 보조 에이전트 디스패치

작업을 격리된 보조 에이전트에게 맡기려면 `subagent_spawn`을 사용합니다. 디스패치 전에 프롬프트 템플릿(예: `implementer-prompt.md`, `task-reviewer-prompt.md`)을 채웁니다. 보조 에이전트 도구가 없으면 도구 호출을 지어내지 말고 그 자리에서 작업을 직접 합니다.

## 작업 추적

체크리스트 추적에는 `write_todos`를 사용합니다. 스킬 체크리스트 항목마다 할 일을 하나씩 만들고, 진행하면서 in_progress/completed로 표시합니다. `write_todos`를 쓸 수 없으면 `write_file`/`edit_file`로 마크다운 작업 파일을 유지합니다.
