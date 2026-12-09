# AGENTS.md

이 파일은 AI 코딩 에이전트(Claude Code, Cursor, Copilot, Antigravity 등)가 이 저장소의 코드를 다룰 때 따를 지침을 제공합니다.

> **범위:** 이 파일은 [`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills) 저장소 자체에서 작업하는 에이전트를 위한 설정입니다. 다른 프로젝트나 전역 에이전트 설정으로 복사해서 쓰라는 파일이 아닙니다. 재사용할 자산은 이 파일이 아니라 `skills/`에 있는 스킬입니다.

## 저장소 개요

시니어 소프트웨어 엔지니어를 위한 Claude.ai와 Claude Code용 스킬 모음입니다. 스킬은 Claude와 코딩 에이전트의 능력을 확장하는 패키지 형태의 지침과 스크립트입니다.

## OpenCode 연동

OpenCode는 `skill` 도구와 이 저장소의 `/skills` 디렉터리를 기반으로 하는 **스킬 중심 실행 모델**을 사용합니다.

### 핵심 규칙

- 작업이 어떤 스킬과 맞으면 반드시 그 스킬을 호출해야 합니다
- 스킬은 `skills/<skill-name>/SKILL.md`에 있습니다
- 적용할 스킬이 있으면 직접 구현하지 않습니다
- 스킬 지침은 일부만 적용하지 말고 항상 그대로 따릅니다

### 의도 → 스킬 매핑

에이전트는 사용자의 의도를 스킬에 자동으로 연결해야 합니다.

- 기능 / 새로운 기능 → `spec-driven-development`, 이어서 `incremental-implementation`, `test-driven-development`
- 계획 / 작업 분해 → `planning-and-task-breakdown`
- 버그 / 실패 / 예상 밖 동작 → `debugging-and-error-recovery`
- 코드 검토 → `code-review-and-quality`
- 리팩터링 / 단순화 → `code-simplification`
- API 또는 인터페이스 설계 → `api-and-interface-design`
- UI 작업 → `frontend-ui-engineering`
- 접근성 감사 / a11y 검토 → `accessibility-engineering`

### 수명 주기 매핑(암묵적 명령)

OpenCode는 `/spec`이나 `/plan` 같은 슬래시 명령을 지원하지 않습니다.

대신 에이전트가 내부적으로 다음 수명 주기를 따라야 합니다.

- DEFINE → `spec-driven-development`
- PLAN → `planning-and-task-breakdown`
- BUILD → `incremental-implementation` + `test-driven-development`
- VERIFY → `debugging-and-error-recovery`
- REVIEW → `code-review-and-quality`
- SHIP → `shipping-and-launch`

### 실행 모델

모든 요청에 대해 다음을 따릅니다.

1. 적용할 스킬이 있는지 판단합니다(가능성이 1%라도 있으면 확인합니다)
2. `skill` 도구로 알맞은 스킬을 호출합니다
3. 스킬 워크플로를 엄격하게 따릅니다
4. 필수 단계(명세, 계획 등)가 끝난 뒤에만 구현으로 넘어갑니다

### 착각 방지

다음과 같은 생각은 틀렸으므로 무시해야 합니다.

- "스킬을 쓰기에는 너무 작은 일이다"
- "그냥 빠르게 구현하면 된다"
- "먼저 맥락부터 모으겠다"

올바른 행동:

- 항상 스킬이 있는지 먼저 확인하고 사용합니다

이렇게 하면 OpenCode가 Claude Code와 비슷하게, 워크플로가 온전히 강제되는 상태로 동작합니다.

## 오케스트레이션: 페르소나, 스킬, 명령

이 저장소에는 조합할 수 있는 세 계층이 있습니다. 각 계층은 역할이 다르므로 혼동하면 안 됩니다.

- **스킬**(`skills/<name>/SKILL.md`) — 단계와 종료 기준이 있는 워크플로입니다. *어떻게*에 해당합니다. 의도가 맞으면 반드시 거치는 단계입니다.
- **페르소나**(`agents/<role>.md`) — 관점과 출력 형식을 가진 역할입니다. *누가*에 해당합니다.
- **슬래시 명령**(`.claude/commands/*.md`) — 사용자가 직접 쓰는 진입점입니다. *언제*에 해당합니다. 오케스트레이션 계층입니다.

조합 규칙: **오케스트레이터는 사용자(또는 슬래시 명령)입니다. 페르소나는 다른 페르소나를 호출하지 않습니다.** 페르소나는 스킬을 호출할 수 있습니다.

이 저장소가 권장하는 다중 페르소나 오케스트레이션 패턴은 **병렬 분기(fan-out) 후 병합 단계를 두는 방식** 하나뿐입니다. `/ship`이 `code-reviewer`, `security-auditor`, `test-engineer`를 동시에 실행하고 그 보고서를 종합할 때 이 방식을 씁니다. 어떤 페르소나를 부를지 결정하는 "라우터" 페르소나는 만들지 마세요. 그 일은 슬래시 명령과 의도 매핑의 몫입니다.

결정 매트릭스는 [docs/agents.md](docs/agents.md)를, 전체 패턴 목록은 [references/orchestration-patterns.md](references/orchestration-patterns.md)를 참고하세요.

**Claude Code 상호 운용:** `agents/`의 페르소나는 Claude Code 보조 에이전트(이 플러그인의 `agents/` 디렉터리에서 자동으로 발견됨)로도, Agent Teams 팀원(생성할 때 이름으로 참조)으로도 동작합니다. 두 가지 플랫폼 제약이 우리 규칙과 맞아떨어집니다. 보조 에이전트는 다른 보조 에이전트를 생성할 수 없고, 팀은 중첩할 수 없습니다. 플러그인 에이전트는 `hooks`, `mcpServers`, `permissionMode` 머리말 필드를 조용히 무시합니다.

## 새 스킬 만들기

> **시작하기 전에:** [CONTRIBUTING.md](CONTRIBUTING.md#before-proposing-a-new-skill)의 사전 점검을 실행하고, 카탈로그를 검색하고, 열린 PR을 확인하고(`gh pr list --state open`), 아이디어가 [docs/skill-anatomy.md](docs/skill-anatomy.md)에 맞는지 확인하고, PR 설명에서 빈틈이 있는 이유를 설명하세요. 새 스킬 아이디어 대부분은 기존 스킬이나 열린 PR과 겹칩니다. 거의 중복되는 스킬을 새로 만들기보다 기존 스킬을 확장하는 쪽을 택하세요. 이 절차의 유일한 기준 문서는 CONTRIBUTING.md입니다.

이 저장소의 스킬은 마크다운 우선입니다. 각 스킬은 `skills/<kebab-case-name>/SKILL.md`에 있으며 YAML 머리말(`name`, `description`)을 갖고, 다음 절 구조를 따릅니다: 개요(Overview), 사용 시점(When to Use), 절차(Process), 흔한 착각(Common Rationalizations), 위험 신호(Red Flags), 검증(Verification). `scripts/` 디렉터리는 스킬이 실행 가능한 도우미를 제공할 때만 추가합니다. 대부분의 스킬은 마크다운만 있고, 스킬별 zip 패키지는 없습니다.

전체 형식, 이름 규칙, 머리말 규칙, 보조 파일 기준, 작성 원칙은 스킬 구조의 유일한 기준 문서인 [docs/skill-anatomy.md](docs/skill-anatomy.md)를 보세요. 그 내용을 여기서 다시 쓰지 말고 링크로 연결하세요.
