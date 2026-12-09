# 플랫폼 중립적 문장 — A단계 설계

## 배경

Superpowers는 여러 에이전트 런타임(Claude Code, Codex, Cursor, OpenCode, Copilot CLI, Gemini CLI)에 배포됩니다. 스킬 내용과 보조 문서는 처음에 Claude Code를 기준으로 쓰였고, 어떤 런타임의 에이전트에든 해당하는 곳에서도 "Claude"를 씁니다. OpenAI의 vendored fork(openai/plugins#217)는 전면 재작성을 시도했는데, 과거 귀속 경로, 모델 이름, 플랫폼별 설치 지침을 고쳐 쓰는 등 군데군데 명백히 잘못되었습니다. 우리는 그 실수를 피하면서, 플랫폼 중심 표현이 실제로 부수적인 곳에서는 제거하려 합니다.

전체 작업은 참조 유형별로 단계를 나눕니다. **이 명세는 A단계만 다룹니다.** 플랫폼과 무관한 맥락에서 "Claude"를 언급하는 일반적인 3인칭 문장입니다. 이후 단계(설정 파일 참조, 마케팅 문구, 도구 이름 참조)는 이 명세의 범위 밖이며 각자 명세를 갖습니다.

## 범위 안

다음 위치에서 "Claude"를 일반 문장으로 언급한 경우:

- `skills/*/SKILL.md`와 활성 스킬 디렉터리의 보조 `.md` 파일
- `skills/writing-skills/anthropic-best-practices.md`
- `README.md` (플랫폼 마케팅이 아니라 일반 문장인 경우만)

여기에 조어 한 건의 이름 변경이 더해집니다. `skills/writing-skills/SKILL.md`에서 **Claude Search Optimization (CSO) → Skill Discovery Optimization (SDO)**.

## 범위 밖

- **플랫폼/런타임 진술** — "In Claude Code:", 설치 지침, 도구 매핑 참조. (D단계 후보.)
- **설정 파일 참조** — CLAUDE.md, AGENTS.md, GEMINI.md 우선순위 목록과 "프로젝트 규약을 둘 위치" 안내. (B단계.)
- **도구 이름 참조** — `Skill`, `Bash`, `Read`, `Task`, `TodoWrite`. 스킬은 Claude Code의 도구 어휘로 쓰여 있고, 기존 `references/{codex,copilot,gemini}-tools.md` 파일이 이를 매핑합니다. (이 명세를 쓸 당시에는 이를 미루거나 건너뛸 계획이었습니다. 결국 E단계에서 다루게 되어, 활성 스킬 전반에서 도구 이름을 동작 중심 표현으로 바꾸고 플랫폼별 도구 참조를 같은 어휘로 통일했습니다.)
- **README의 마케팅 문구** — "Superpowers for Claude Code", 플랫폼 이름이 붙은 설치 섹션. (C단계.)
- **과거 산출물** — `docs/plans/*.md`, `docs/superpowers/specs/*.md`, `CREATION-LOG.md`. 날짜가 찍힌 시점 기록이므로, 고쳐 쓰면 역사를 고쳐 쓰는 셈입니다.
- **모델 식별자** — Claude Haiku / Sonnet / Opus. 실제 제품 이름입니다.
- **파일 이름 / URL 참조** — `CLAUDE.md`, `claude.com`, `claude-plugin/`, `~/.claude/` 아래 경로.
- **`anthropic-best-practices.md` 파일 이름** — 안의 문장은 다시 쓰더라도 파일 이름은 출처를 따라 그대로 둡니다.

## 대체 문체

영어로 자연스럽게 읽히도록 섞어 씁니다.

- **2인칭 — "your agent"**: 스킬 작성자에게 *그들의* 런타임을 이야기할 때
  - "your agent reads the description"
- **3인칭 — "the agent" / "agents" / "an agent"**: 시스템 동작을 일반적으로 설명할 때
  - "Future agents find your skills"
  - "Use words an agent would search for"
  - "Agents read SKILL.md only when the skill becomes relevant"

주변 문장에 맞는 것을 고르세요. 어색한 표현을 감수하면서까지 일관성을 강요하지 않습니다. 자연스러우면 항상 "the agent"라고 하기보다 복수형("future agents", "agents read")을 씁니다.

### "Claude"로 남겨 두는 예외

- 모델 이름: Claude Haiku, Claude Sonnet, Claude Opus
- 파일 이름과 URL: `CLAUDE.md`, `claude.com`, `~/.claude/`
- 런타임 자체를 가리키는 곳의 브랜드 플랫폼 이름 "Claude Code" (이후 단계에서 처리)

### 조어 이름 변경

- **Claude Search Optimization (CSO) → Skill Discovery Optimization (SDO)**
  - `skills/writing-skills/SKILL.md`에 섹션 제목과 주변 문장으로 나타납니다. 제목, 약어, 같은 파일 안의 상호 참조를 모두 바꿉니다.

## 영향받는 파일

예외를 제외한 `grep` 결과를 바탕으로 한 대략적인 개수입니다.

| 파일 | 일반 문장 언급 |
|------|------------------------|
| `skills/writing-skills/SKILL.md` | 약 12 (CSO 제목 + 본문 포함) |
| `skills/writing-skills/anthropic-best-practices.md` | 약 30 |
| `skills/writing-skills/examples/CLAUDE_MD_TESTING.md` | 약 1 — 파일 이름은 그대로 둠 (CLAUDE.md 테스트 산출물이므로). "Variant C: Claude.AI Emphatic Style" 제목도 그대로 둠 (특정 문체를 가리키는 라벨이므로) |
| `README.md` | 약 1 |

최종 목록은 구현 중에 필터링한 grep을 다시 실행해 확정합니다.

## 커밋 계획

원자적 커밋 네 개를 순서대로 만듭니다.

1. `skills/writing-skills/SKILL.md`에서 **CSO → SDO 이름 변경**. 기계적이고 독립적이며, 용어를 바꾸기로 마음이 바뀌어도 되돌리기 쉽습니다.
2. **활성 스킬 문장** — `anthropic-best-practices.md`를 제외한 `skills/*/SKILL.md`와 보조 `.md` 전반에서 일반적인 "Claude" → "agent" 형태로 교체.
3. **`anthropic-best-practices.md` 문장** — 같은 교체 규칙. 이 파일은 외부 문서를 가져와 고친 것이므로 별도 커밋으로 둡니다. 변경을 분리해 두면 나중에 업스트림과 조정할 때 읽기 쉽습니다.
4. **README.md 문장** *(필터링 후 일반 문장 언급이 남아 있을 때만)*. 없으면 건너뜁니다.

각 커밋 메시지에는 단계("Phase A")와 구분("rename CSO to SDO", "agent prose in active skills" 등)을 적어, 일련의 커밋이 스스로 설명이 되게 합니다.

## 검증

각 커밋 뒤에:

- `grep -rn "Claude" <touched-paths>` — 남은 결과는 모두 문서화된 예외(모델 이름, 파일 이름, URL, "Claude Code" 플랫폼 이름, 과거 산출물)에 속해야 합니다.
- 수정한 파일을 처음부터 끝까지 읽습니다. 교체로 인해 문장 흐름, 대명사 호응, 목록 병렬성이 깨지지 않아야 합니다.
- 실행할 테스트는 없습니다. 문장만 바꾸는 작업입니다.

마지막 커밋 뒤에:

- 수정한 스킬을 실제 세션에서 훑어보며 어색하게 읽히는 곳이 없는지 확인합니다.

## 비목표

- 동작, 구조, 제목(CSO→SDO 제외), 예시, 코드 블록, YAML 머리말을 바꾸지 않습니다.
- 새 섹션, 안내 상자, 호환성 메모를 추가하지 않습니다.
- 수정하면서 교체 이상으로 문장을 "개선"하지 않습니다.
