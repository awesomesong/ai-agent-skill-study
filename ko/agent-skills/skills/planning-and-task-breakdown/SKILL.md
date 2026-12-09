---
name: planning-and-task-breakdown
description: 작업을 순서가 있는 태스크로 분해합니다. 명세나 명확한 요구사항이 있고 작업을 구현 가능한 태스크로 나눠야 할 때 사용합니다. 작업이 너무 커서 시작하기 어려울 때, 범위를 추정해야 할 때, 병렬 작업이 가능할 때 사용합니다.
---

# 계획 수립과 태스크 분해

## 개요

작업을 명시적인 인수 기준(acceptance criteria)이 있는 작고 검증 가능한 태스크로 분해합니다. 좋은 태스크 분해는 작업을 안정적으로 완수하는 에이전트와 엉망으로 뒤엉킨 결과를 내놓는 에이전트의 차이를 만듭니다. 모든 태스크는 한 번의 집중된 세션에서 구현, 테스트, 검증할 수 있을 만큼 작아야 합니다.

## 사용 시점

- 명세가 있고 그것을 구현 가능한 단위로 나눠야 할 때
- 태스크가 너무 크거나 모호해서 시작하기 어려울 때
- 작업을 여러 에이전트나 세션에 병렬로 나눠야 할 때
- 범위를 사람에게 전달해야 할 때
- 구현 순서가 분명하지 않을 때

**사용하지 않을 때:** 범위가 뻔한 단일 파일 변경이거나, 명세에 이미 잘 정의된 태스크가 들어 있을 때.

## 계획 수립 과정

### 1단계: 계획 모드에 진입

코드를 작성하기 전에, 읽기 전용 모드로 동작합니다.

- 명세와 관련 코드베이스 부분을 읽습니다
- 기존 패턴과 관례를 파악합니다
- 컴포넌트 간 의존성을 매핑합니다
- 위험과 미지의 요소를 기록합니다

**계획하는 동안에는 코드를 작성하지 않습니다.** 산출물은 `tasks/plan.md`에 저장하는 계획 문서와 태스크 목록 대상(task list target)에 기록하는 태스크 목록이며(출력 파일 참고, 기본값은 `tasks/todo.md`), 구현이 아닙니다.

### 2단계: 의존성 그래프 파악

무엇이 무엇에 의존하는지 매핑합니다.

```
Database schema
    │
    ├── API models/types
    │       │
    │       ├── API endpoints
    │       │       │
    │       │       └── Frontend API client
    │       │               │
    │       │               └── UI components
    │       │
    │       └── Validation logic
    │
    └── Seed data / migrations
```

구현 순서는 의존성 그래프를 아래에서 위로 따릅니다. 기반을 먼저 만듭니다.

### 3단계: 수직으로 자르기

데이터베이스를 전부 만들고, 그다음 API를 전부, 그다음 UI를 전부 만드는 대신, 한 번에 하나의 완전한 기능 경로를 만듭니다.

**나쁨 (수평 슬라이싱):**
```
Task 1: Build entire database schema
Task 2: Build all API endpoints
Task 3: Build all UI components
Task 4: Connect everything
```

**좋음 (수직 슬라이싱):**
```
Task 1: User can create an account (schema + API + UI for registration)
Task 2: User can log in (auth schema + API + UI for login)
Task 3: User can create a task (task schema + API + UI for creation)
Task 4: User can view task list (query + API + UI for list view)
```

각 수직 슬라이스는 동작하고 테스트 가능한 기능을 전달합니다.

### 4단계: 태스크 작성

각 태스크는 마크다운 태스크 목록에 들어가든 외부 트래커의 항목으로 들어가든(출력 파일 참고) 이 구조를 따릅니다.

```markdown
## Task [N]: [Short descriptive title]

**Description:** One paragraph explaining what this task accomplishes.

**Acceptance criteria:**
- [ ] [Specific, testable condition]
- [ ] [Specific, testable condition]

**Verification:**
- [ ] Tests pass: [the repository's focused-test command]
- [ ] Build succeeds: [the repository's build command]
- [ ] Manual check: [description of what to verify]

**Dependencies:** [Task numbers this depends on, or "None"]

**Files likely touched:**
- `src/path/to/file.ts`
- `tests/path/to/test.ts`

**Estimated scope:** [Small: 1-2 files | Medium: 3-5 files | Large: 5+ files]
```

### 5단계: 순서 배치와 체크포인트

태스크를 다음과 같이 배열합니다.

1. 의존성이 충족된다(기반을 먼저 만든다)
2. 각 태스크가 시스템을 동작하는 상태로 남긴다
3. 검증 체크포인트가 2-3개 태스크마다 있다
4. 위험이 큰 태스크는 앞쪽에 둔다(빨리 실패한다)

태스크 목록 대상에 명시적인 체크포인트를 추가합니다.

```markdown
## Checkpoint: After Tasks 1-3
- [ ] All tests pass
- [ ] Application builds without errors
- [ ] Core user flow works end-to-end
- [ ] Review with human before proceeding
```

## 태스크 크기 가이드라인

| 크기 | 파일 | 범위 | 예시 |
|------|-------|-------|---------|
| **XS** | 1 | 단일 함수 또는 설정 변경 | 검증 규칙 추가 |
| **S** | 1-2 | 컴포넌트 하나 또는 엔드포인트 하나 | 새 API 엔드포인트 추가 |
| **M** | 3-5 | 기능 슬라이스 하나 | 사용자 등록 흐름 |
| **L** | 5-8 | 여러 컴포넌트에 걸친 기능 | 필터링과 페이지네이션이 있는 검색 |
| **XL** | 8+ | **너무 큼. 더 쪼갭니다** | — |

태스크가 L 이상이면 더 작은 태스크로 나눠야 합니다. 에이전트는 S와 M 태스크에서 가장 잘 수행합니다.

**태스크를 더 쪼개야 할 때:**
- 한 번의 집중된 세션(대략 2시간 이상의 에이전트 작업)보다 오래 걸릴 때
- 인수 기준을 3개 이하의 글머리 항목으로 설명할 수 없을 때
- 서로 독립적인 둘 이상의 서브시스템(예: 인증과 결제)을 건드릴 때
- 태스크 제목에 "그리고"를 쓰고 있는 자신을 발견할 때(두 개의 태스크라는 신호)

## 출력 파일

- **계획 문서:** 구현 계획을 `tasks/plan.md`에 저장합니다. 이것은 항상 마크다운 파일입니다. 설계 결정, 위험, 미해결 질문은 개별 트래커 이슈에 깔끔하게 대응되지 않기 때문입니다.
- **태스크 목록:** 각 태스크를 **태스크 목록 대상**(아래 정의)에 기록합니다.

`tasks/` 디렉터리가 없다면 만듭니다.

**미완료 계획을 절대 덮어쓰지 않습니다.** `tasks/plan.md`나 `tasks/todo.md`를 쓰기 전에, 이미 존재하는지, 그리고 체크되지 않은 태스크가 남아 있는지 확인합니다.

- 같은 작업을 다시 계획하는 경우(사용자가 이 계획의 수정이나 확장을 요청함) → 기존 파일을 그 자리에서 갱신합니다.
- 다른 작업인 경우 → **멈추고 묻습니다.** 체크되지 않은 태스크가 다른 세션에서 한창 만드는 중일 수 있습니다. 기존 파일을 스스로 삭제, 덮어쓰기, 이름 변경하지 않습니다. 충돌을 제시하고 사용자가 결정하게 합니다(이전 계획을 먼저 끝내거나, 명시적으로 폐기하거나, 새 계획을 둘 곳을 알려 줌).

같은 규칙이 외부 태스크 목록 대상에도 적용됩니다. 새 항목을 위한 자리를 만들려고 다른 계획의 열린 트래커 항목을 일괄 종료하거나 삭제하지 않습니다.

### 태스크 목록 대상

태스크 목록 대상은 태스크와 체크포인트를 기록하는 곳입니다. 이 스킬에서 한 번만 정의하며, 이 스킬의 다른 모든 언급은 이것을 따릅니다.

- **기본값: `tasks/todo.md`의 체크리스트 형식 마크다운 파일.** `/build` 명령과 다른 하위 도구가 기대하는 관례입니다. 프로젝트가 달리 정하지 않는 한 이것을 사용합니다.
- **외부 트래커:** 프로젝트의 에이전트 규칙(`CLAUDE.md`, `AGENTS.md` 등)이나 사용자가 이슈 트래커(예: GitHub Issues, Jira, Linear, `bd`/beads)를 지정했다면, `tasks/todo.md`를 쓰는 대신 태스크마다 트래커 항목을 하나씩 만듭니다. 4단계의 구조를 트래커의 필드에 대응시킵니다. 인수 기준과 검증 단계는 항목 본문에, 의존성은 트래커의 연결 메커니즘(`bd dep add`, "blocked by" 등)으로 처리합니다. 5단계의 체크포인트도 트래커 항목으로 기록하거나, 트래커에 자연스러운 대응이 없다면 계획 문서의 체크리스트로 기록합니다.

외부 트래커를 사용할 때는 `tasks/plan.md`에 그 사실을 적어(예: "태스크는 Linear 프로젝트 FOO에서 추적") 하위 단계와 이후 세션이 어디를 봐야 하는지 알게 하고, 계획 문서의 태스크 목록 섹션은 중복된 체크리스트가 아니라 트래커 항목 ID나 링크의 순서 있는 색인으로 유지합니다.

## 계획 문서 템플릿

```markdown
# Implementation Plan: [Feature/Project Name]

Source spec: [path to the spec this plan was generated from, e.g. SPEC.md or SPEC-<change>.md; omit if no spec]

## Overview
[One paragraph summary of what we're building]

## Architecture Decisions
- [Key decision 1 and rationale]
- [Key decision 2 and rationale]

## Task List

### Phase 1: Foundation
- [ ] Task 1: ...
- [ ] Task 2: ...

### Checkpoint: Foundation
- [ ] Tests pass, builds clean

### Phase 2: Core Features
- [ ] Task 3: ...
- [ ] Task 4: ...

### Checkpoint: Core Features
- [ ] End-to-end flow works

### Phase 3: Polish
- [ ] Task 5: ...
- [ ] Task 6: ...

### Checkpoint: Complete
- [ ] All acceptance criteria met
- [ ] Ready for review

## Risks and Mitigations
| Risk | Impact | Mitigation |
|------|--------|------------|
| [Risk] | [High/Med/Low] | [Strategy] |

## Open Questions
- [Question needing human input]
```

태스크가 외부 트래커에 있을 때는, 위의 태스크 목록 섹션을 중복된 체크리스트가 아니라 트래커 항목 ID나 링크의 순서 있는 색인으로 유지합니다.

## 병렬화 기회

여러 에이전트나 세션을 쓸 수 있을 때:

- **병렬화해도 안전:** 독립적인 기능 슬라이스, 이미 구현된 기능의 테스트, 문서화
- **순차여야 함:** 데이터베이스 마이그레이션, 공유 상태 변경, 의존성 체인
- **조율이 필요함:** API 계약을 공유하는 기능(먼저 계약을 정의한 뒤 병렬화)

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|---|---|
| "하면서 알아낼게" | 그렇게 하면 엉망으로 뒤엉키고 재작업하게 됩니다. 10분의 계획이 몇 시간을 아낍니다. |
| "태스크는 뻔해" | 그래도 적어 두세요. 명시적인 태스크가 숨은 의존성과 잊힌 예외 상황을 드러냅니다. |
| "계획은 오버헤드야" | 계획이 곧 작업입니다. 계획 없는 구현은 그저 타이핑일 뿐입니다. |
| "머릿속에 다 담을 수 있어" | 컨텍스트 창은 유한합니다. 글로 쓴 계획은 세션 경계와 압축을 넘어 살아남습니다. |
| "예전 `tasks/plan.md`는 낡았으니 그냥 교체할게" | 체크되지 않은 태스크가 다른 세션에서 한창 만드는 중일 수 있습니다. 덮어쓰면 다른 곳에는 없는 작업 상태가 사라집니다. 멈추고 물으세요. |

## 위험 신호

- 서면 태스크 목록 없이 구현을 시작함
- 다른 작업에 대한 체크되지 않은 태스크가 남은 `tasks/plan.md`나 `tasks/todo.md`를 묻지 않고 덮어씀
- 프로젝트가 외부 트래커를 지정했는데 `tasks/todo.md`를 씀(또는 태스크를 둘에 흩어 놓음)
- 인수 기준 없이 "기능을 구현한다"라고만 쓴 태스크
- 계획에 검증 단계가 없음
- 모든 태스크가 XL 크기임
- 태스크 사이에 체크포인트가 없음
- 의존성 순서를 고려하지 않음

## 검증

구현을 시작하기 전에 확인합니다.

- [ ] 모든 태스크에 인수 기준이 있다
- [ ] 모든 태스크에 검증 단계가 있다
- [ ] 태스크 의존성이 파악되었고 올바르게 정렬되었다
- [ ] 태스크가 태스크 목록 대상(기본값 `tasks/todo.md`)에 기록되었다
- [ ] 사용자의 명시적 확인 없이 기존의 미완료 계획을 덮어쓰지 않았다
- [ ] 어떤 태스크도 약 5개를 넘는 파일을 건드리지 않는다
- [ ] 주요 단계 사이에 체크포인트가 있다
- [ ] 사람이 계획을 검토하고 승인했다

## 참고

인수 기준은 태스크별이며 "올바른 것을 만들었는가?"에 답합니다. 이는 프로젝트 전체의 완료 정의(Definition of Done), 즉 모든 태스크가 완료로 인정받기 전에 넘어야 하는 상시 기준 위에 놓입니다. `references/shared/definition-of-done.md`를 참고하세요.
