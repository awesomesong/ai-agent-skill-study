# GitHub Copilot에서 agent-skills 사용하기

이 가이드는 VS Code의 Copilot을 다룹니다. 독립 실행형 `copilot` 명령줄 도구는 [copilot-cli-setup.md](copilot-cli-setup.md)를 보세요.

**설치하면 실제로 얻는 것:** 스킬입니다. 설치된 스킬은 각각 머리말의 `name`을 딴 슬래시 명령이 됩니다. `/spec-driven-development`, `/test-driven-development` 같은 식입니다. `npx skills add addyosmani/agent-skills`와 아래의 수동 복사는 둘 다 스킬만 설치합니다. 두 방법 모두 이 저장소의 짧은 수명 주기 래퍼(`/spec`, `/plan`, `/build`, `/test`, `/review`, `/ship`)는 복사하지 않습니다. 그것들은 `.claude/commands/`에 있는 Claude Code 명령입니다. 전체 스킬 이름을 쓰거나 직접 별칭을 추가하세요. [수명 주기 워크플로](#lifecycle-workflows)를 참고하세요.

> **`/spec`, `/plan`, `/build`, `/test`, `/review`, `/code-simplify`, `/webperf`, `/ship`은 Copilot에 나타나지 않습니다.** 이것들은 Claude Code 명령이고, Copilot은 `.claude/commands/`를 읽지 않습니다. 설치 후에 보이지 않는 것은 빠뜨린 단계가 아니라 예상된 동작입니다. 대신 스킬 자체의 이름으로 호출하세요. `/spec` 대신 `/spec-driven-development`, `/plan` 대신 `/planning-and-task-breakdown`처럼 쓰며, 전체 대응표는 [수명 주기 워크플로](#lifecycle-workflows)에 있습니다. VS Code에서는 짧은 형태가 필요하면 [짧은 별칭](#optional-short-spec-style-aliases)을 직접 추가할 수 있습니다.

## 설정

### Copilot 지침

Copilot은 저장소의 `.github/skills`, `.claude/skills`, `.agents/skills` 디렉터리를 사용해 에이전트 스킬을 만드는 것을 지원합니다.

```bash
mkdir -p .github/skills/test-driven-development .github/skills/code-review-and-quality

# Create files for essential skills
cat /path/to/agent-skills/skills/test-driven-development/SKILL.md > .github/skills/test-driven-development/SKILL.md
cat /path/to/agent-skills/skills/code-review-and-quality/SKILL.md > .github/skills/code-review-and-quality/SKILL.md
```

어느 방법을 쓰든 결과는 위 세 프로젝트 경로 중 하나 아래에 스킬 디렉터리마다 `SKILL.md`가 하나씩 있는 구조입니다. 전역/사용자 플래그로 실행한 설치 도구는 다른 곳에 씁니다. 출력에서 사용한 경로를 확인하세요. Copilot Chat에서 `/skills`를 실행하면 **Configure Skills** 메뉴가 열리며, 무엇이 검색됐는지 확인할 수 있습니다.

자세한 내용은 [GitHub Copilot용 에이전트 스킬 만들기](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/create-skills)와 VS Code의 [에이전트 스킬](https://code.visualstudio.com/docs/agent-customization/agent-skills) 가이드를 참고하세요.

### 에이전트 페르소나 (*.agent.md)

Copilot은 특화된 에이전트 페르소나를 지원합니다. agent-skills의 에이전트를 사용하세요.

> **중요:** GitHub Copilot은 커스텀 에이전트 파일 이름이 `*.agent.md`여야 합니다.
> `*.md`라는 이름의 파일은 Copilot이 조용히 무시합니다.
> 자세한 내용은 [VS Code 커스텀 에이전트 문서](https://code.visualstudio.com/docs/copilot/customization/custom-agents#_custom-agent-file-structure)를 보세요.

```bash
# Create the agents directory and copy agent definitions
mkdir -p .github/agents
cp /path/to/agent-skills/agents/code-reviewer.md .github/agents/code-reviewer.agent.md
cp /path/to/agent-skills/agents/test-engineer.md .github/agents/test-engineer.agent.md
cp /path/to/agent-skills/agents/security-auditor.md .github/agents/security-auditor.agent.md
```

Copilot Chat에서 에이전트를 호출합니다.
- `@code-reviewer Review this PR`
- `@test-engineer Analyze test coverage for this module`
- `@security-auditor Check this endpoint for vulnerabilities`

### 커스텀 지침 (사용자 수준)

모든 저장소에서 쓰고 싶은 스킬은 다음과 같이 설정합니다.

1. VS Code → Settings → GitHub Copilot → Custom Instructions를 엽니다
2. 가장 자주 쓰는 스킬의 요약을 추가합니다

## 권장 구성

### .github/copilot-instructions.md

GitHub Copilot은 `.github/copilot-instructions.md`를 통한 프로젝트 수준 지침을 지원합니다.

```markdown
# Project Coding Standards

## Testing
- Write tests before code (TDD)
- For bugs: write a failing test first, then fix (Prove-It pattern)
- Test hierarchy: unit > integration > e2e (use the lowest level that captures the behavior)
- Run `npm test` after every change

## Code Quality
- Review across five axes: correctness, readability, architecture, security, performance
- Every PR must pass: lint, type check, tests, build
- No secrets in code or version control

## Implementation
- Build in small, verifiable increments
- Each increment: implement → test → verify → commit
- Never mix formatting changes with behavior changes

## Boundaries
- Always: Run tests before commits, validate user input
- Ask first: Database schema changes, new dependencies
- Never: Commit secrets, remove failing tests, skip verification
```

### 특화된 에이전트

Copilot Chat에서 목표가 분명한 검토 워크플로에 이 에이전트들을 사용하세요.

## 수명 주기 워크플로

스킬은 기본적으로 사용자가 호출할 수 있으므로, 검색되기만 하면 수명 주기 전체를 스킬 자체의 이름으로 쓸 수 있습니다. 추가 설정은 필요 없습니다.

| 워크플로 | Copilot 호출 | 비고 |
|----------|--------------------|-------|
| 정의 | `/spec-driven-development` | 코드를 쓰기 전에 구조화된 명세를 작성합니다 |
| 계획 | `/planning-and-task-breakdown` | `tasks/plan.md`와 `tasks/todo.md`를 만듭니다 |
| 구축 | `/incremental-implementation` | `/test-driven-development`와 함께 사용합니다. 한 번에 한 조각씩 |
| 검증 | `/test-driven-development` | 레드-그린-리팩터, 버그에는 Prove-It |
| 검토 | `/code-review-and-quality` | 다섯 축 검토 |
| 접근성 감사 | `/accessibility-engineering` | WCAG 2.2 AA 감사. 저장소의 짧은 명령 래퍼는 `/a11y`입니다 |
| 출시 | `/shipping-and-launch` | 출시 준비 상태 |

`/`를 입력하면 이 워크스페이스에 실제로 로드된 항목을 볼 수 있습니다.

자연어가 대안이며, 슬래시 명령이 보이든 보이지 않든 모든 Copilot 화면에서 동작합니다.

> Use the spec-driven-development skill to write a spec for [the feature].

> Use the code-review-and-quality skill to review my staged changes.

### 선택 사항: 짧은 `/spec` 스타일 별칭

VS Code의 확장 호스트 로컬 에이전트는 `.github/prompts/<name>.prompt.md`에 있는 [프롬프트 파일](https://code.visualstudio.com/docs/agent-customization/prompt-files)을 지원하며, 각 파일은 `/<name>` 슬래시 명령이 됩니다. Agent Host는 프롬프트 파일을 **사용하지 않습니다**. 거기서는 위의 스킬 이름을 쓰세요.

별칭은 스킬 하나로 가는 얇은 단축키일 뿐입니다. 이 저장소의 Claude Code 명령이 하는 오케스트레이션, 즉 `/build auto`의 한 번 승인으로 계획부터 구현까지 하는 과정이나 `/ship`의 병렬 페르소나 분산 실행은 이 별칭이 구현하지 않습니다. 그것을 Copilot에서 재현하는 일은 별도의 작업이며 파일 하나짜리 별칭으로 해결되지 않습니다. 기본으로는 스킬 이름을 쓰고, 짧은 형태가 추가 파일을 만들 가치가 있을 때만 별칭을 쓰세요.

기존 파일을 덮어쓰지 않고 하나를 만듭니다.

```bash
mkdir -p .github/prompts
[ -e .github/prompts/spec.prompt.md ] || cat > .github/prompts/spec.prompt.md <<'EOF'
---
description: Write a structured spec before writing code
---

Use the spec-driven-development skill.

Ask clarifying questions about the objective and target users, core features and
acceptance criteria, stack preferences and constraints, and known boundaries.
Then write a spec covering objective, commands, project structure, code style,
testing strategy, and boundaries. Save it as SPEC.md in the project root and
confirm with me before any code is written.
EOF
```

창을 다시 불러온 다음 `/spec`을 입력하세요.

나머지는 파일 이름만 바꿔(파일 이름이 곧 명령 이름입니다) 같은 `mkdir`/`cat` 블록을 실행하고, `description`과 본문은 이 표에서 가져오세요. 스킬 이름만이 아니라 `---` 머리말 아래의 **본문 전체를 교체**하세요. 명세 본문의 SPEC.md와 확인 질문 지침은 정의 단계에만 속하며, 남겨 두면 `/plan`이나 `/test`가 명세를 쓰게 됩니다.

| 별칭 파일 | `description` | 전체 본문 — 머리말 아래의 모든 내용 |
|------------|---------------|--------------------------------------------------|
| `.github/prompts/plan.prompt.md` | Break an approved spec into ordered, verifiable tasks | Use the planning-and-task-breakdown skill. Read the spec, then break the work into small, independently verifiable tasks, each with acceptance criteria and explicit dependency order. Save the result to `tasks/plan.md` and `tasks/todo.md`. Write no product code — show me the plan and wait for my approval. |
| `.github/prompts/build.prompt.md` | Implement the next planned task, test-first | Use the incremental-implementation and test-driven-development skills. Read `tasks/plan.md` and `tasks/todo.md`, then take the next unchecked task and only that one. Write a failing test first, make it pass, refactor, run the suite, and tick the task off. Stop there and report what changed. |
| `.github/prompts/test.prompt.md` | Write tests before the code that satisfies them | Use the test-driven-development skill. For new behavior, write a failing test that captures it before any implementation. For a bug, reproduce it with a failing test first, then fix it. Run the suite after each step and show me the red and the green output. |

`.claude/commands/*.md`를 그대로 복사하지 말고 본문을 직접 쓰거나 이 표에서 가져오세요. 그 파일들은 스킬을 `agent-skills:<name>`으로 참조하는데, 이는 Claude Code 플러그인 네임스페이스라 Copilot에게는 아무 의미가 없습니다.

### 스킬 슬래시 명령이 나타나지 않을 때

먼저 예상된 경우를 배제하세요. 보이지 않는 명령이 짧은 수명 주기 래퍼(`/spec`, `/plan`, `/build`, `/test`, `/review`, `/ship`)뿐이라면 문제가 없는 것입니다. 이것들은 Claude Code 명령이라 Copilot에는 나타나지 않습니다(맨 위의 안내 참고). 아래 단계는 `/spec-driven-development` 같은 스킬 자체의 이름도 보이지 않을 때를 위한 것입니다.

순서대로 확인하세요. `/spec-driven-development`가 없는 것과 `/spec`이 없는 것은 원인이 다릅니다.

1. **스킬이 어디에 설치됐는지 확인합니다.** 각 스킬에는 `SKILL.md`가 들어 있는 자기만의 디렉터리가 필요합니다. 이 가이드가 쓰는 프로젝트 수준 경로는 `.github/skills/`, `.claude/skills/`, `.agents/skills/`입니다. 하지만 전역/사용자 플래그로 실행한 설치 도구는 워크스페이스 밖(`~/.agents/skills/` 등)에 쓰므로, 세 곳 어디에도 없는 스킬은 개인용으로 설치됐을 수 있습니다. 실제 경로를 [VS Code 에이전트 스킬 문서](https://code.visualstudio.com/docs/agent-customization/agent-skills)와 대조해 확인하고, 프로젝트 범위를 원했다면 프로젝트에 다시 설치하세요.
2. **머리말을 확인합니다.** `name`이 있어야 하고 유효해야 합니다. 그것이 곧 슬래시 명령입니다. 머리말에서 사용자 호출을 끈 스킬은 나타나지 않습니다.
3. **Configure Skills 메뉴를 확인합니다.** `/skills`를 실행해 이 스킬이 여기서 활성화되어 있는지 확인하세요.
4. **새 세션을 시작합니다.** 새로 추가한 스킬이 대화 도중에는 항상 반영되지는 않습니다.
5. **호스트를 확인합니다.** `/spec-driven-development`는 되는데 직접 만든 `/spec` 별칭이 안 된다면 프롬프트 파일을 읽지 않는 Agent Host를 쓰고 있을 가능성이 높습니다.
6. **버전을 확인합니다.** VS Code(**Help → About**)와 Copilot Chat 확장을 보세요. 스킬을 슬래시 명령으로 쓰는 기능은 비교적 최근 것이므로 둘 중 하나라도 뒤처져 있으면 업데이트하세요.

## 사용 팁

1. **지침을 간결하게 유지하세요** — Copilot 지침은 초점이 분명할 때 가장 잘 동작합니다. 스킬 파일 전체를 넣지 말고 핵심 규칙을 요약하세요.
2. **검토에는 에이전트를 사용하세요** — code-reviewer, test-engineer, security-auditor 에이전트는 Copilot의 에이전트 모델에 맞게 설계되었습니다.
3. **채팅에서 참조하세요** — 특정 단계에서 작업할 때는 관련 스킬 내용을 Copilot Chat에 붙여 넣어 맥락을 주세요.
4. **PR 검토와 함께 쓰세요** — code-reviewer 에이전트 페르소나로 Copilot이 PR을 검토하도록 설정하세요.
