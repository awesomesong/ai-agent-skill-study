# Claude Code에서 쓰는 pstack

pstack 스킬은 Cursor의 이름을 씁니다. Claude Code에서는 세션마다 이 파일을 한 번 읽은 뒤, 스킬에 나오는 Cursor 이름을 아래 표로 대응시키세요. `<pstack>`은 `skills/`와 `docs/`가 들어 있는 폴더를 뜻합니다. Cursor 필드에 해당하는 행이 없으면 그 필드를 버리고 그렇게 했다고 말하세요. 도구 스키마가 거부하는 필드나 값은 절대 넘기지 마세요.

## 도구

| Cursor | Claude Code |
| --- | --- |
| `Task` | `Agent` |
| `AskQuestion` | `AskUserQuestion`. `-p` 모드에서는 없으므로 일반 텍스트로 묻습니다. |
| 할 일 목록을 열거나, 단계를 할 일 목록 도구로 복사하기 | 세션이 제공하면 `TodoWrite`를 사용합니다. 아니면 답변에 목록을 두고 단계마다 갱신합니다. |
| 다른 pstack 스킬 실행(`/name` 또는 "the **name** skill") | `<pstack>/skills/<name>/SKILL.md`를 `Read`하고 따릅니다. `Skill` 도구는 대부분의 pstack 스킬을 거부합니다. 사용자에게 입력하라고 알릴 때는 `/pstack:<name>`으로 씁니다. |
| `Grep`, `Glob` | 세션에 `Grep`이나 `Glob`이 없으면 `rg`를 쓴 `Bash`. |

## 보조 에이전트 필드

| Cursor | Claude Code |
| --- | --- |
| `subagent_type: generalPurpose` | `subagent_type: "general-purpose"` |
| `poteto-agent`, `comment-sicko` | `pstack:poteto-agent`, `pstack:comment-sicko` |
| `poteto-agent` 파일의 `model:` 줄 | Cursor 슬러그가 들어 있습니다. `pstack:poteto-agent`를 생성하는 모든 `Agent` 호출에 모델 표에 따라 대응시킨 `model`과 `effort`를 넘겨서, 그 슬러그가 API에 닿지 않게 합니다. |
| `readonly: true` | `subagent_type: "Explore"`. `Bash`가 유지되므로 브리프에 "do not edit files"도 쓰고, 끝난 뒤 `git status`를 확인합니다. |
| `readonly: false` | `general-purpose`. 세션의 MCP 서버가 유지됩니다. |
| `environment: "cloud"` | `isolation: "worktree"`. 작업자가 체크아웃할 브랜치나 커밋을 명시합니다. |
| `environment: "local"` | 생략합니다. |
| `cloud_base_branch: <b>` | 작업자에게 먼저 `<b>`를 체크아웃하라고 알립니다. |
| `run_in_background: true` | 생략합니다. 보조 에이전트는 기본적으로 백그라운드에서 실행되고 끝나면 알려 줍니다. |
| `resume` | 새 에이전트를 생성하고 이전 결과를 브리프에 붙여 넣습니다. |
| `file_attachments` | 브리프에 경로를 나열합니다. |

## 모델

| Cursor | Claude Code |
| --- | --- |
| `claude-<family>-<version>-<effort>[-fast]`, 예: `claude-opus-5-5-xhigh` | `model: "opus"`와 `effort: "xhigh"`. `model`은 `opus`, `sonnet`, `haiku`, `fable`만 받습니다. `-fast`는 버립니다. |
| `gemini-*` 또는 Claude가 아닌 슬러그 | `model`을 생략해서 에이전트가 세션 모델로 실행되게 하고, 그렇게 했다고 말합니다. |
| `auto` 또는 `inherit-parent` | `model`을 생략합니다. |
| `pstack-models.mdc` 규칙, `~/.cursor/rules/pstack-models.mdc` | `~/.claude/rules/pstack-models.md`. Claude Code가 새 세션마다 이를 불러오므로 역할 줄은 이미 컨텍스트에 있습니다. 없다면 파일을 읽습니다. 파일이나 해당 역할의 줄이 없으면 스킬의 기본 슬러그를 씁니다. |
| 역할 값 `<model> <effort>`, 예: `opus high` | `model: "opus"`와 `effort: "high"`. |

## setup-pstack

Claude Code는 `~/.claude/rules/`의 모든 `.md` 파일을 새 세션마다 불러오므로, `setup-pstack`은 규칙을 거기에 씁니다. 다음 변경을 적용해 그 단계를 따르세요.

- 감지. 감지된 모델은 `Agent` 도구 스키마가 나열하는 `model` 값이며, 각각에 `effort` 값 중 하나를 붙입니다. 실제 모델은 `opus xhigh`처럼 `<model> <effort>`로 씁니다. effort가 마지막 토큰이므로 예산 단계가 그대로 동작합니다.
- 기본값. 각 기본 슬러그를 위 행에 따라 대응시킵니다. `claude-opus-5-5-xhigh-fast`는 `opus xhigh`, `claude-opus-5-5-high-fast`는 `opus high`, `claude-fable-5-2-high`는 `fable high`, `gemini-4-neon-xhigh`는 `inherit-parent`입니다.
- 쓰기. 머리말 없이 `~/.claude/rules/pstack-models.md`를 쓰고, 이어서 주석 줄, `# budget` 줄, 5단계의 역할별 한 줄을 씁니다. 파일 전체를 덮어씁니다. 역할 줄을 `CLAUDE.md`나 `AGENTS.md`에 넣지 마세요.

## 경로

| Cursor | Claude Code |
| --- | --- |
| `.cursor/skills/`, `~/.cursor/skills/` | `.claude/skills/`, `~/.claude/skills/` |
| `~/.cursor/plugins/`, `.cursor-plugin/plugin.json` | `~/.claude/plugins/`, `.claude-plugin/plugin.json` |
| `.cursor/rules/*.mdc`, 항상 적용되는 규칙 | `CLAUDE.md`, `CLAUDE.md`가 없으면 `AGENTS.md`. Claude Code는 `.mdc` 파일을 읽지 않습니다. 모델 규칙은 예외입니다. 모델 절을 보세요. |
| `https://github.com/cursor/plugins/blob/main/pstack/<path>` | 해당 파일이 있으면 `<pstack>/<path>`. 플러그인에는 스킬, `docs/guide/`, `README.md`가 포함되어 있습니다. 로컬 사본을 읽고 가져오지 마세요. 사용자가 링크가 필요할 때는 URL을 알려 줍니다. |
| `~/.cursor/projects/<slug>/agent-transcripts/`의 기록 | `~/.claude/projects/<slug>/<session>.jsonl`. 슬러그는 작업 공간 경로에서 `/`와 `.`을 각각 `-`로 바꾼 것이며, `/Users/you/proj`는 `-Users-you-proj`가 됩니다. 그 폴더 바로 아래에서 가장 최근의 `.jsonl`이 현재 세션입니다. 그 `<session>/subagents/` 폴더에 보조 에이전트 기록이 있습니다. 이 작업 공간의 폴더만 읽으세요. |

## Cursor 전용 기능

Claude Code에는 Cursor Automations, Bugbot, Cursor 클라우드 에이전트, 내장 PR 도구가 없습니다. 어떤 단계에 그중 하나가 필요하면 답변에 `Skipped in Claude Code: <step>. <reason>.`이라는 한 줄을 남기고 다음 단계로 넘어가세요. 멈추거나, 묻거나, 다시 시도하지 마세요. 나중 단계가 건너뛴 단계의 산출물(URL이나 키 등)을 필요로 하면 자리 표시자를 남기고 그 줄에 이름을 적습니다.

| Cursor | Claude Code |
| --- | --- |
| Cursor Automations: 루틴, `update_state` 루틴 호출, `api2.cursor.sh/automations` 웹훅, 루틴 깨우기, `SendToUser` 비밀 값 요청 | 그 한 줄을 남기고 건너뜁니다. |
| Bugbot | GitHub PR의 Bugbot 댓글은 일반 검토 스레드이므로, 단계가 알려 주는 포지(forge) 명령으로 분류합니다. PR에 Bugbot 확인이나 댓글이 없다면 Bugbot을 시작하거나, 기다리거나, 설정하는 단계는 건너뜁니다. |
| Cursor 클라우드 에이전트 | `environment: "cloud"`는 보조 에이전트 필드에서처럼 워크트리로 대응됩니다. 대시보드 상태나 전용 머신처럼 클라우드 에이전트 자체가 필요한 단계는 건너뜁니다. |
| 내장 PR 도구 | 단계가 알려 주는 포지 명령(예: `gh pr create`)을 사용합니다. 이것은 건너뜀이 아니므로 줄을 남기지 않습니다. |
