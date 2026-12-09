---
name: documentation-and-adrs
description: 결정과 문서를 기록하고, 문서가 설명하는 코드에서 벗어났는지(드리프트)를 감지합니다. 아키텍처 결정(ADR)이나 설계 선택의 근거를 문서화해야 할 때, 공개 API를 변경하거나 기능을 출시할 때, 문서가 낡았거나 설명 대상 코드와 맞지 않을 수 있을 때, 어떤 모듈 문서가 여전히 정확한지 가려낼 때, 또는 문서가 조용히 다시 낡아 가지 못하도록 검사를 구성할 때 사용합니다.
---

# 문서화와 ADR

## 개요

코드만이 아니라 결정을 문서화합니다. 가장 가치 있는 문서는 *왜*를 담습니다. 결정에 이르게 한 맥락, 제약, 트레이드오프입니다. 코드는 *무엇*을 만들었는지 보여 주고, 문서는 *왜 이렇게 만들었는지*와 *어떤 대안을 고려했는지*를 설명합니다. 이 맥락은 앞으로 코드베이스에서 일할 사람과 에이전트에게 필수적입니다.

## 사용 시점

- 중요한 아키텍처 결정을 내릴 때
- 경쟁하는 접근 방식 중에서 고를 때
- 공개 API를 추가하거나 변경할 때
- 사용자에게 보이는 동작을 바꾸는 기능을 출시할 때
- 새 팀원(또는 에이전트)을 프로젝트에 온보딩할 때
- 같은 것을 반복해서 설명하고 있는 자신을 발견할 때

**사용하지 않을 때:** 자명한 코드를 문서화하지 않습니다. 코드가 이미 말하는 바를 되풀이하는 주석을 달지 않습니다. 버려질 프로토타입에는 문서를 쓰지 않습니다.

## 아키텍처 결정 기록 (ADR)

ADR은 중요한 기술 결정 뒤에 있는 추론을 담습니다. 쓸 수 있는 문서 중 가장 가치가 높습니다.

### ADR을 써야 할 때

- 프레임워크, 라이브러리, 주요 의존성을 고를 때
- 데이터 모델이나 데이터베이스 스키마를 설계할 때
- 인증 전략을 선택할 때
- API 아키텍처를 정할 때(REST vs. GraphQL vs. tRPC)
- 빌드 도구, 호스팅 플랫폼, 인프라 중에서 고를 때
- 되돌리는 데 비용이 많이 드는 모든 결정

### 먼저 기존 관례에 맞춥니다

ADR을 만들기 전에, 확립된 관례가 있는지 사용 가능한 저장소 맥락을 살펴봅니다. 기존 ADR, 프로젝트 지침, ADR 관련 설정이나 도구(예: `.adr-dir` 파일)입니다. 확립된 관례는 아래 기본값보다 우선합니다. 다음을 맞춥니다.

- **위치와 형식**: 예: `docs/adr/*.md`, `Documentation/Decisions/*.rst`, MADR 레이아웃, 또는 `adr-tools` 구성. 기존 디렉터리, 파일 확장자, 마크업(Markdown 대 reStructuredText)을 맞춥니다.
- **번호 매기기와 이름 짓기**: 기존 순번과 파일명 패턴(`ADR-004-Title.rst`, `0004-title.md`, …)을 이어 갑니다. 001부터 다시 시작하거나 두 번째 체계를 도입하지 않습니다.
- **섹션 제목**: 이 템플릿의 것을 강요하지 말고 프로젝트의 제목 세트를 재사용합니다.

사용 가능한 증거가 서로 충돌하면, 조용히 또 다른 체계를 도입하지 말고 충돌을 드러냅니다. 관례를 확립할 수 없을 때만 아래 기본값을 적용합니다.

### ADR 템플릿

ADR은 순번을 매겨 `docs/decisions/`에 저장합니다(프로젝트가 이미 다른 위치를 쓰는 경우는 제외. 위 참고).

```markdown
# ADR-001: Use PostgreSQL for primary database

## Status
Proposed | Accepted | Superseded by ADR-XXX | Deprecated

## Date
2025-01-15

## Context
We need a primary database for the task management application. Key requirements:
- Relational data model (users, tasks, teams with relationships)
- ACID transactions for task state changes
- Support for full-text search on task content
- Managed hosting available (for small team, limited ops capacity)

## Decision
Use PostgreSQL with Prisma ORM.

## Alternatives Considered

### MongoDB
- Pros: Flexible schema, easy to start with
- Cons: Our data is inherently relational; would need to manage relationships manually
- Rejected: Relational data in a document store leads to complex joins or data duplication

### SQLite
- Pros: Zero configuration, embedded, fast for reads
- Cons: Limited concurrent write support, no managed hosting for production
- Rejected: Not suitable for multi-user web application in production

### MySQL
- Pros: Mature, widely supported
- Cons: PostgreSQL has better JSON support, full-text search, and ecosystem tooling
- Rejected: PostgreSQL is the better fit for our feature requirements

## Consequences
- Prisma provides type-safe database access and migration management
- We can use PostgreSQL's full-text search instead of adding Elasticsearch
- Team needs PostgreSQL knowledge (standard skill, low risk)
- Hosting on managed service (Supabase, Neon, or RDS)
```

### ADR 수명 주기

```
PROPOSED → ACCEPTED → (SUPERSEDED or DEPRECATED)
```

- **오래된 ADR을 삭제하지 않습니다.** 역사적 맥락을 담고 있습니다.
- 결정이 바뀌면, 이전 ADR을 참조하고 대체하는 새 ADR을 씁니다.

## 인라인 문서화

### 주석을 달아야 할 때

*무엇*이 아니라 *왜*를 주석으로 답니다.

```typescript
// BAD: Restates the code
// Increment counter by 1
counter += 1;

// GOOD: Explains non-obvious intent
// Rate limit uses a fixed window that opens on the first request after the
// previous one expires, not on a clock schedule. Known gap: a client can spend
// the full limit just before a reset and again just after (2x in a moment)
if (now - windowStart > WINDOW_SIZE_MS) {
  counter = 0;
  windowStart = now;
}
```

### 주석을 달지 말아야 할 때

```typescript
// Don't comment self-explanatory code
function calculateTotal(items: CartItem[]): number {
  return items.reduce((sum, item) => sum + item.price * item.quantity, 0);
}

// Don't leave TODO comments for things you should just do now
// TODO: add error handling  ← Just add it

// Don't leave commented-out code
// const oldImplementation = () => { ... }  ← Delete it, git has history
```

### 알려진 함정을 문서화합니다

```typescript
/**
 * IMPORTANT: This function must be called before the first render.
 * If called after hydration, it causes a flash of unstyled content
 * because the theme context isn't available during SSR.
 *
 * See ADR-003 for the full design rationale.
 */
export function initializeTheme(theme: Theme): void {
  // ...
}
```

## API 문서화

공개 API(REST, GraphQL, 라이브러리 인터페이스)의 경우:

### 타입과 함께 인라인으로 (TypeScript에 권장)

```typescript
/**
 * Creates a new task.
 *
 * @param input - Task creation data (title required, description optional)
 * @returns The created task with server-generated ID and timestamps
 * @throws {ValidationError} If title is empty or exceeds 200 characters
 * @throws {AuthenticationError} If the user is not authenticated
 *
 * @example
 * const task = await createTask({ title: 'Buy groceries' });
 * console.log(task.id); // "task_abc123"
 */
export async function createTask(input: CreateTaskInput): Promise<Task> {
  // ...
}
```

### REST API용 OpenAPI / Swagger

```yaml
paths:
  /api/tasks:
    post:
      summary: Create a task
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateTaskInput'
      responses:
        '201':
          description: Task created
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Task'
        '422':
          description: Validation error
```

## README 구조

모든 프로젝트에는 다음을 다루는 README가 있어야 합니다.

```markdown
# Project Name

One-paragraph description of what this project does.

## Quick Start
1. Clone the repo
2. Install dependencies: `npm install`
3. Set up environment: `cp .env.example .env`
4. Run the dev server: `npm run dev`

## Commands
| Command | Description |
|---------|-------------|
| `npm run dev` | Start development server |
| `npm test` | Run tests |
| `npm run build` | Production build |
| `npm run lint` | Run linter |

## Architecture
Brief overview of the project structure and key design decisions.
Link to ADRs for details.

## Contributing
How to contribute, coding standards, PR process.
```

## 변경 로그 유지보수

출시된 기능에 대해:

```markdown
# Changelog

## [1.2.0] - 2025-01-20
### Added
- Task sharing: users can share tasks with team members (#123)
- Email notifications for task assignments (#124)

### Fixed
- Duplicate tasks appearing when rapidly clicking create button (#125)

### Changed
- Task list now loads 50 items per page (was 20) for better UX (#126)
```

## 에이전트를 위한 문서화

AI 에이전트의 맥락을 위한 특별한 고려 사항:

- **CLAUDE.md / 규칙 파일**: 에이전트가 따르도록 프로젝트 관례를 문서화합니다
- **명세 파일**: 에이전트가 올바른 것을 만들도록 명세를 최신으로 유지합니다
- **ADR**: 과거 결정이 왜 내려졌는지 에이전트가 이해하도록 돕습니다(재결정을 방지)
- **인라인 함정 주석**: 에이전트가 알려진 함정에 빠지지 않게 합니다

## 문장 검토

기술적 내용을 확인한 뒤에는, 그 문서를 쓸 사람들을 위해 문장을 검토합니다. 표현을 더 명확하게 다듬더라도 결정이나 그 한계가 바뀌어서는 안 됩니다.

1. 편집 후에도 살아남아야 하는 세부 사항을 표시합니다. 이름, 숫자와 단위, 명령, 경로, 링크, 조건, 트레이드오프, 불확실성입니다. 이것들을 사용 가능한 코드와 결정 맥락에 비추어 확인하고, 뒷받침할 수 없는 것은 표시합니다.
2. 상투적인 도입부, 홍보성 형용사, 반복되는 요약을 독자가 필요로 하는 구체적인 정보로 바꿉니다. 근거 없는 주장을 지어낸 예시나 더 강한 보장으로 대체하지 않습니다. 필요한 기술적 반복과 프로젝트에서 확립된 용어는 유지합니다.
3. 편집한 문서를 원본 및 출처와 비교합니다. 잃어버린 한정어나 단서를 복원하고, 명령과 코드 예제가 문서에 적힌 대로 여전히 동작하는지 확인하며, 풀리지 않은 사실 관계 문제는 매끄럽게 다듬어 없애지 말고 설명합니다.

## 문서 드리프트

작성 당시에는 사실이었던 문서도 코드가 변한 뒤에도 여전히 권위 있게 읽힙니다. 문서가 낡았을 수 있을 때는 문서가 얼마나 자신 있게 들리는지가 아니라 버전 관리로 판단합니다.

```bash
code=$(git log -1 --format=%H -- src/rate-limiter.js)
doc=$(git log -1 --format=%H -- docs/rate-limiter.md)
shallow=$(git rev-parse --git-path shallow)
if [ -z "$code" ] || [ -z "$doc" ]; then echo "can't tell: no commit touches one of the paths"
elif [ -f "$shallow" ] && grep -qx -e "$code" -e "$doc" "$shallow"; then
  echo "can't tell: shallow boundary commit, older history was not fetched"
elif [ "$code" = "$doc" ]; then echo "current: changed together"
elif git merge-base --is-ancestor "$doc" "$code"; then echo "stale: code changed after the doc"
elif git merge-base --is-ancestor "$code" "$doc"; then echo "current: doc changed after the code"
else echo "can't tell"; fi
```

순서가 없는 이력(갈라진 브랜치, 리베이스, 얕은 경계로 갈라진 쌍)은 "판단할 수 없음"을 뜻합니다. 그렇게 말하고, 결코 최신이라고 보고하지 않습니다. 얕은(shallow) 클론은 경계에서 실패합니다. git은 가져온 가장 오래된 커밋을 루트로 취급하므로, 경계 아래에서 마지막으로 바뀐 모든 경로가 그 커밋으로 귀결되고, 그런 두 경로는 같은 것으로 비교되어 검사가 함께 바뀐 적 없는 파일들에 대해 "current: changed together"라고 보고합니다. `--depth 1`이면 그 경계가 곧 팁(tip)이므로 모든 경로가 거기로 귀결됩니다. 두 커밋이 모두 경계보다 새롭다면, 검사가 읽는 어떤 것도 잘려 나가지 않았으므로 통상의 답이 유효하며, 클론이 얕다는 이유만으로 포기하지 않습니다. CI 체크아웃은 기본적으로 얕으므로, 답이 중요할 때는 답하기 전에 이력을 요청합니다(`git fetch --unshallow`). 비어 있는 두 답(이름이 바뀐 경로, 오타, 추적되지 않는 파일)도 변경을 함께 했다는 증거가 되지 못합니다.

변경 로그가 있는 문서를 고칠 때는, 왜 바뀌었는지를 밝히는 날짜가 적힌 항목을 덧붙입니다. 이전 항목을 다시 쓰거나 합치지 않습니다. git이 옛 텍스트를 보관하지만, 이유를 담은 기록은 그 로그뿐이기 때문입니다.

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|---|---|
| "코드가 스스로 문서야" | 코드는 무엇을 보여 줍니다. 왜인지, 어떤 대안이 기각되었는지, 어떤 제약이 적용되는지는 보여 주지 않습니다. |
| "API가 안정되면 문서를 쓸게" | 문서화하면 API는 더 빨리 안정됩니다. 문서는 설계의 첫 번째 테스트입니다. |
| "아무도 문서를 안 읽어" | 에이전트가 읽습니다. 미래의 엔지니어가 읽습니다. 3개월 뒤의 당신이 읽습니다. |
| "ADR은 오버헤드야" | 10분짜리 ADR이 6개월 뒤 같은 결정을 두고 벌이는 2시간짜리 논쟁을 막습니다. |
| "주석은 낡아" | *왜*에 대한 주석은 안정적입니다. *무엇*에 대한 주석이 낡습니다. 그래서 전자만 쓰는 것입니다. |
| "여기 온 김에 변경 로그를 정리할게" | git은 옛 텍스트를 담고 있고, 로그는 이유를 담고 있습니다. 그것을 다시 쓰면 추론의 유일한 사본이 사라지고 보존되는 것은 없습니다. |

## 위험 신호

- 서면 근거가 없는 아키텍처 결정
- 문서도 타입도 없는 공개 API
- 프로젝트 실행 방법을 설명하지 않는 README
- 삭제하지 않고 주석 처리해 둔 코드
- 몇 주째 그대로 있는 TODO 주석
- 중요한 아키텍처 선택이 있는데 ADR이 없는 프로젝트
- 의도를 설명하지 않고 코드를 되풀이하는 문서
- 덧붙이지 않고 다시 쓴 변경 로그
- 문서와 해당 코드의 커밋 순서를 판단할 수 없었는데도 최신이라고 부른 문서

## 검증

문서화 후:

- [ ] 모든 중요한 아키텍처 결정에 ADR이 있다
- [ ] README가 빠른 시작, 명령, 아키텍처 개요를 다룬다
- [ ] API 함수에 매개변수와 반환 타입 문서가 있다
- [ ] 알려진 함정이 필요한 곳에 인라인으로 문서화되어 있다
- [ ] 주석 처리된 코드가 남아 있지 않다
- [ ] 규칙 파일(CLAUDE.md 등)이 최신이고 정확하다
- [ ] 문장 편집이 근거 없는 보장을 더하지 않으면서 원본의 세부 사항, 결정의 트레이드오프, 한정어를 보존한다
- [ ] 변경 로그는 다시 쓰지 않고 덧붙였다
- [ ] 낡았는지 판단할 수 없었던 문서는 최신이 아니라 "판단할 수 없음"으로 보고되었다
