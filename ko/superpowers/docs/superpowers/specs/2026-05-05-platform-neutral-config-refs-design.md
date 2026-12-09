# 플랫폼 중립적 설정 파일 참조 — B단계 설계

## 배경

A단계(`2026-05-05-platform-neutral-prose-design.md` 참고)에서는 일반적인 3인칭 "Claude" 서술을 에이전트 중립적인 표현으로 바꿨습니다. 이번 단계는 그다음 범주를 다룹니다. 스킬 안에서 플랫폼별 지침 파일(CLAUDE.md, AGENTS.md, GEMINI.md)을 가리키는 부분입니다.

이 플러그인은 여러 하니스에서 실행되고, 하니스마다 자기 지침 파일을 읽습니다. 스킬이 CLAUDE.md만 유일한 파일인 것처럼 적어 두면, Codex / Gemini CLI / OpenCode에서는 성립하지 않는 Claude Code 중심의 가정이 됩니다.

## 범위 안

활성 스킬의 구체적인 두 줄입니다.

1. **`skills/writing-skills/SKILL.md:58`** — `Project-specific conventions (put in CLAUDE.md)`
2. **`skills/receiving-code-review/SKILL.md:30`** — `"You're absolutely right!" (explicit CLAUDE.md violation)`

## 범위 밖

- **`skills/using-superpowers/SKILL.md:22, 26`** — 지시 우선순위 목록입니다. 이 목록은 이미 세 파일(CLAUDE.md, GEMINI.md, AGENTS.md)을 모두 포괄적으로 적고 있어 올바릅니다. 이 섹션은 다중 플랫폼 플러그인에서 *무엇이 사용자 지시로 인정되는가*에 대한 실제 주장을 하고 있기 때문입니다. 변경이 필요 없습니다.
- **역사적 / 예시 산출물:**
  - `skills/systematic-debugging/CREATION-LOG.md` — 출처 경로(`~/.claude/CLAUDE.md`)는 역사적 사실입니다.
  - `skills/writing-skills/examples/CLAUDE_MD_TESTING.md` — 파일 전체가 CLAUDE.md 내용 변형을 테스트하는 실제 사례입니다. 파일명, 본문, `testing-skills-with-subagents.md`에서 이 파일을 가리키는 참조는 모두 그대로 둡니다. 이를 정규화하면 예시의 의미가 사라집니다.
- **플랫폼 도구 참조** — D단계 후보:
  - `skills/using-superpowers/SKILL.md:40` (GEMINI.md에 관한 Gemini CLI 도구 매핑 메모)
  - `skills/using-superpowers/references/gemini-tools.md` (`save_memory`가 GEMINI.md에 저장됨)

## 치환 규칙

범위 안의 각 줄에 하나씩, 서로 다른 판단 두 가지입니다.

### 규칙 1: "프로젝트별 관례를 어디에 둘 것인가"

`writing-skills/SKILL.md:58`:

- **수정 전:** `Project-specific conventions (put in CLAUDE.md)`
- **수정 후:** `Project-specific conventions (put in your instructions file)`

파일명 하나를 고르지 않고 일반적인 표현을 씁니다. 하니스마다 읽는 파일이 다르고(CLAUDE.md, AGENTS.md, GEMINI.md 등) 스킬이 그중 하나를 가정해서는 안 됩니다. 플랫폼별 선호 파일을 명시하기에 알맞은 곳은 플랫폼 도구 참조 문서(`references/{codex,copilot,gemini}-tools.md`)입니다.

### 규칙 2: "(explicit CLAUDE.md violation)" 괄호 표현

`receiving-code-review/SKILL.md:30`:

- **수정 전:** `"You're absolutely right!" (explicit CLAUDE.md violation)`
- **수정 후:** `"You're absolutely right!" (explicit instruction-file violation)`

이 괄호 표현은 실제로 역할을 합니다. 이 문구가 문체상 나쁜 정도가 아니라, 많은 사용자가 자기 지침 파일에 적어 두는 규칙을 적극적으로 어긴다는 신호입니다. "지침 파일(instruction file)"은 AGENTS.md / CLAUDE.md / GEMINI.md를 통틀어 가리키는 자연스러운 플랫폼 공통 용어이며, 파일명 하나를 고르거나 "흔한"으로 표현을 누그러뜨리지 않고도 원래의 신호를 유지합니다.

## 커밋 계획

원자적 커밋을 다음 순서로 만듭니다.

1. **`writing-skills/SKILL.md`** — "프로젝트 관례를 어디에 둘 것인가" 줄에서 CLAUDE.md → "your instructions file"
2. **`receiving-code-review/SKILL.md`** — 위반 괄호 표현에서 CLAUDE.md → instruction-file
3. **플랫폼 도구 참조 문서** — 각 `references/{codex,copilot,gemini}-tools.md`에 플랫폼별로 선호하는 지침 파일명(CLAUDE.md, AGENTS.md, GEMINI.md 등)을 추가해, 독자가 "your instructions file"을 실제 파일명으로 풀어서 볼 수 있게 합니다.

각 커밋 메시지에는 "Phase B"와 해당 부분을 명시합니다.

## 검증

각 커밋 뒤에:

- 주변 문단을 읽어 문법과 의미가 여전히 통하는지 확인합니다.
- `grep -n "CLAUDE\.md" <touched-file>` — 활성 본문에 남은 결과가 없어야 합니다(예외는 이미 문서화되어 있습니다).

두 커밋이 모두 끝난 뒤에:

- `grep -rn "CLAUDE\.md" skills/`는 문서화된 예외(CREATION-LOG, CLAUDE_MD_TESTING과 이를 가리키는 참조, using-superpowers의 우선순위 목록)만 반환해야 합니다.

## 비목표

- `using-superpowers/SKILL.md`의 우선순위 목록 순서는 건드리지 않습니다. CLAUDE.md / GEMINI.md / AGENTS.md의 순서를 바꾸는 것은 치환이 아니라 미적인 변경이므로 이번 범위 밖입니다.
- `examples/CLAUDE_MD_TESTING.md`의 이름이나 내용을 바꾸지 않습니다.
- Gemini-CLI 전용 도구 참조(D단계 후보)는 수정하지 않습니다.

## 구현 메모

여기에 적은 B단계는 커밋 세 개와 Claude Code 외 플랫폼 도구 참조 세 개를 다뤘습니다. 구현에서는 한 걸음 더 나아가, 대칭을 위해 네 번째 참조인 `references/claude-code-tools.md`를 커밋 `8505703`에서 추가했습니다. 그래서 Claude Code의 지침 파일 관례와 도구 이름 목록이 주변 스킬 본문에 암묵적으로 흩어져 있지 않고 다른 참조와 나란히 놓입니다. 이 추가는 이 명세에서 예상하지 못한 것이지만 명세의 의도와 일치합니다.
