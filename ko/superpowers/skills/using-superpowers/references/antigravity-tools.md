# Antigravity CLI (`agy`) 도구 대응표

스킬은 동작("보조 에이전트를 투입한다", "할 일을 만든다", "파일을 읽는다")으로 말합니다. Antigravity CLI(`agy`)에서는 이 동작이 아래 도구로 대응됩니다.

| 스킬이 요청하는 동작 | Antigravity CLI의 대응 도구 |
|----------------------|----------------------|
| 보조 에이전트 투입(`Subagent (general-purpose):` 템플릿) | 내장 `TypeName`을 지정한 `invoke_subagent` — 모든 기능이 필요한 작업에는 `self`, 읽기 전용에는 `research` |
| 작업 추적("할 일을 만든다", "완료로 표시한다") | **작업 아티팩트(task artifact)** — `IsArtifact: true`와 `ArtifactType: "task"`를 지정한 `write_to_file`([작업 추적](#task-tracking) 참고). 백그라운드 프로세스를 관리하는 `manage_task`는 **아닙니다**. |

## 작업 추적

Antigravity에는 **할 일 도구가 없습니다**(`manage_task`는 백그라운드
프로세스를 관리하는 도구로 `list`/`kill`/`status`/`send_input`을 제공하며
체크리스트가 *아닙니다*). 스킬이 할 일 목록을 만들거나 작업을 추적하라고
하면 **작업 아티팩트**를 관리하세요. `write_to_file`(`IsArtifact: true`,
`ArtifactMetadata.ArtifactType: "task"`)로 저장한 마크다운 체크리스트이며,
진행하면서 `replace_file_content` / `multi_replace_file_content`로 편집합니다.

여러 단계로 된 작업을 시작할 때는 계획의 모든 단계를 나열한 작업
아티팩트를 만드세요. 각 단계를 마칠 때마다 아티팩트를 편집해 완료(`- [x]`)로
표시합니다. 계획이 바뀌면 체크리스트를 갱신하세요. 항상 최신 상태로
유지하세요. 무엇이 남았는지에 대한 신뢰할 수 있는 기준이며, 대화가
길어지면 각 단계를 시작하기 전에 다시 읽으세요.
