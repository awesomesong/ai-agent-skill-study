---
name: spec-driven-development
description: "코딩하기 전에 명세를 작성합니다. 새 프로젝트, 기능, 또는 중요한 변경을 시작하는데 아직 명세가 없을 때 사용합니다. 목표와 범위를 담은 PRD나 요구사항 문서를 초안으로 작성할 때, 또는 요구사항이 불분명하거나 모호하거나 막연한 아이디어로만 존재할 때 사용합니다. 하나의 요구사항이 독립적으로 테스트 가능한 여러 기능에 걸쳐 있어, 명세를 쓰기 전에 모듈 단위의 기능 맵으로 분해해야 할 때 사용합니다. 이미 출시된 명세를 발전시킬 때, 즉 V1 범위를 정하거나, 아이디어를 V2 백로그로 미루거나, 기존 기능의 변경에 대한 후속 명세를 쓸 때 사용합니다."
---

# 명세 기반 개발

## 개요

코드를 작성하기 전에 구조화된 명세를 먼저 작성합니다. 명세는 여러분과 사람 엔지니어 사이의 공유된 진실의 원천이며, 무엇을 왜 만드는지, 그리고 언제 끝났다고 알 수 있는지를 정의합니다. 명세 없는 코드는 추측입니다.

## 사용 시점

- 새 프로젝트나 기능을 시작할 때
- 요구사항이 모호하거나 불완전할 때
- 변경이 여러 파일이나 모듈에 걸쳐 있을 때
- 아키텍처 결정을 내리려는 참일 때
- 구현에 30분 넘게 걸릴 작업일 때

**사용하지 않을 때:** 한 줄 수정, 오타 정정, 또는 요구사항이 명백하고 자기완결적인 변경.

## 관문(Gate) 워크플로

명세 기반 개발은 네 단계로 이루어지며, 하나의 요청이 독립적으로 테스트 가능한 여러 기능을 묶고 있을 때만 작동하는 범위 점검(0단계)이 그 앞에 놓입니다. 현재 단계가 검증되기 전에는 다음 단계로 넘어가지 마십시오.

```
SPECIFY ──→ PLAN ──→ TASKS ──→ IMPLEMENT
   │          │        │          │
   ▼          ▼        ▼          ▼
 사람이     사람이    사람이     사람이
 검토       검토      검토       검토
```

### 0단계: 범위 점검

대부분의 요청은 하나의 기능을 설명합니다. 이 요청이 그렇다면 이 단계를 건너뛰고 곧바로 명세 작성(Specify)으로 가십시오. 0단계는 규칙이 아니라 예외를 위한 것이며, 단일 기능 기능에는 어떤 위계도 씌우지 않습니다.

**탐지.** 하나의 요구사항이 독립적으로 테스트 가능한 여러 기능을 묶고 있다면 명세를 쓰기 전에 분해합니다.

- 요구사항이 각자 소비자나 데이터를 가진 별개의 기능(예: 신원, 결제, 알림, 리포팅)을 거론한다
- 인수 기준이 따로 출시되고 검증될 수 있는 묶음들로 군집을 이룬다
- 다른 기능의 요구사항을 다시 쓰지 않고도 한 기능을 잘라내거나 교체할 수 있다

**명세를 쓰기 전에 기능 맵을 제안하십시오.** 작고 검토 가능해야 합니다. 프로젝트 계획이 아니라 모듈 표와 구축 순서입니다.

```markdown
# Capability Map: [Initiative Name]

| Module id | Responsibility | Depends on |
|---|---|---|
| identity | Accounts, sessions, SSO | — |
| billing | Plans, invoices, payments | identity |
| notifications | Email and webhook fan-out | identity |
| reporting | Usage dashboards | billing, notifications |

Build order: identity → billing, notifications → reporting
```

- **안정적인 모듈 id.** 케밥 케이스로, 한 번 정하면 이니셔티브 도중에 이름을 바꾸지 않습니다. 명세, 계획, 하위 명령은 어느 명세가 활성인지 추측하는 대신 이 id로 작업을 선택합니다.
- **의존 방향, 순환 금지.** 화살표는 한 방향으로만 향합니다. 두 모듈이 서로를 필요로 한다면 그것은 하나의 모듈입니다.
- **인터페이스는 경계에 둡니다.** 맵은 `billing`이 `identity`에 의존한다는 사실을 기록하고, 둘 사이의 계약은 제공하는 쪽 모듈의 명세에 속합니다(설계 방법은 `api-and-interface-design` 참고).

**맵도 모든 단계처럼 관문을 거칩니다.** 어떤 모듈 명세도 쓰기 전에 사람이 모듈 경계, 의존 방향, 구축 순서를 검토합니다. 맵이 틀리면 비용이 크고, 열 줄을 검토하는 것은 비용이 크지 않습니다.

**그다음 모듈별로 재귀합니다.** 의존 순서대로 모듈마다 Specify → Plan → Tasks → Implement를 실행합니다. 각 모듈은 그 모듈의 목표, 경계, 성공 기준에 맞춘 자체 명세를 갖습니다. 승인된 맵은 `spec/capability-map.md`로, 각 모듈의 명세는 그 옆 `spec/`에 모듈 id로 이름 붙여(`spec/SPEC-identity.md`, `spec/SPEC-billing.md`) 저장합니다. `/build`는 이미 `spec/` 아래의 명세를 받아들이며 루트가 어지러워지지 않고, 무엇이 있는지의 색인은 파일 이름 추측이 아니라 맵입니다.

### 1단계: 명세 작성(Specify)

상위 수준의 비전으로 시작합니다. 요구사항이 구체화될 때까지 사람에게 명확화 질문을 합니다.

**가정을 즉시 드러내십시오.** 명세 내용을 쓰기 전에 무엇을 가정하고 있는지 나열합니다.

```
ASSUMPTIONS I'M MAKING:
1. This is a web application (not native mobile)
2. Authentication uses session-based cookies (not JWT)
3. The database is PostgreSQL (based on existing Prisma schema)
4. We're targeting modern browsers only (no IE11)
→ Correct me now or I'll proceed with these.
```

모호한 요구사항을 조용히 채우지 마십시오. 명세의 목적은 코드가 작성되기 *전에* 오해를 드러내는 것이고, 가정은 가장 위험한 형태의 오해입니다.

**다음 여섯 가지 핵심 영역을 다루는 명세 문서를 작성하십시오:**

1. **목표(Objective)** — 무엇을 왜 만드는가? 사용자는 누구인가? 성공은 어떤 모습인가?

2. **명령어(Commands)** — 도구 이름만이 아니라 플래그까지 포함한 전체 실행 명령어.
   ```
   Build: npm run build
   Test: npm test -- --coverage
   Lint: npm run lint -- --fix
   Dev: npm run dev
   ```

3. **프로젝트 구조(Project Structure)** — 소스 코드가 있는 곳, 테스트가 들어가는 곳, 문서가 속하는 곳.
   ```
   src/           → Application source code
   src/components → React components
   src/lib        → Shared utilities
   tests/         → Unit and integration tests
   e2e/           → End-to-end tests
   docs/          → Documentation
   ```

4. **코드 스타일(Code Style)** — 스타일을 보여 주는 실제 코드 조각 하나가 세 문단의 설명보다 낫습니다. 명명 규칙, 서식 규칙, 좋은 결과물의 예시를 포함합니다.

5. **테스트 전략(Testing Strategy)** — 어떤 프레임워크인지, 테스트는 어디에 두는지, 커버리지 기대치, 어떤 관심사에 어떤 테스트 수준을 쓰는지.

6. **경계(Boundaries)** — 3단계 체계:
   - **항상 할 것:** 커밋 전 테스트 실행, 명명 규칙 준수, 입력 검증
   - **먼저 물어볼 것:** 데이터베이스 스키마 변경, 의존성 추가, CI 설정 변경
   - **절대 하지 말 것:** 비밀 정보 커밋, vendor 디렉터리 수정, 승인 없이 실패하는 테스트 제거

**명세 템플릿:**

```markdown
# Spec: [Project/Feature Name] — V[N]

## Objective
[What we're building and why. User stories or acceptance criteria.]

## Tech Stack
[Framework, language, key dependencies with versions]

## Commands
[Build, test, lint, dev — full commands]

## Project Structure
[Directory layout with descriptions]

## Code Style
[Example snippet + key conventions]

## Testing Strategy
[Framework, test locations, coverage requirements, test levels]

## Boundaries
- Always: [...]
- Ask first: [...]
- Never: [...]

## Success Criteria
[How we'll know this is done — specific, testable conditions]

## Out of Scope (Deferred)
[Ideas explicitly excluded from this version — the V2 backlog. One line each: what, and why it's deferred.]

## Open Questions
[Anything unresolved that needs human input]
```

**외부 명세 도구:** 이 워크플로는 형식에 구애받지 않습니다. 프로젝트가 이미 OpenSpec이나 다른 명세 시스템을 쓰고 있다면, 중복된 `SPEC.md`를 만들지 말고 그 시스템의 산출물 형식과 저장 관례를 유지하십시오. 이 스킬은 명확화, 내용, 승인 관문을 담당하고, 승인된 명세를 어떻게 표현할지는 외부 도구가 담당합니다.

**지시를 성공 기준으로 재구성하십시오.** 모호한 요구사항을 받으면 구체적인 조건으로 바꿉니다.

```
REQUIREMENT: "Make the dashboard faster"

REFRAMED SUCCESS CRITERIA:
- Dashboard LCP < 2.5s on 4G connection
- Initial data load completes in < 500ms
- No layout shift during load (CLS < 0.1)
→ Are these the right targets?
```

이렇게 하면 "더 빠르게"가 무엇을 뜻하는지 추측하는 대신, 명확한 목표를 향해 반복하고, 재시도하고, 문제를 풀어 갈 수 있습니다.

**명세를 쓴 뒤에는 멈추십시오(CRITICAL).** 명세를 저장한 뒤에는:

1. 요약하고 미해결 질문(Open Questions)을 나열합니다.
2. 사람에게 승인하거나 변경을 요청해 달라고 부탁합니다.
3. **즉시 이번 턴을 멈추십시오.** 이번 턴에 2단계를 시작하거나, `planning-and-task-breakdown`을 호출하거나, 코드를 작성하지 마십시오. 계획은 이후 턴에서 사람이 명세를 승인한 뒤에야 시작합니다.

### 2단계: 계획(Plan)

검증된 명세로 기술 구현 계획을 생성합니다.

1. 주요 구성요소와 그 의존성을 식별합니다
2. 구현 순서(무엇을 먼저 만들어야 하는지)를 정합니다
3. 위험과 완화 전략을 기록합니다
4. 병렬로 만들 수 있는 것과 순차로 해야 하는 것을 구분합니다
5. 단계 사이의 검증 체크포인트를 정의합니다

> 이 단계들 뒤에 있는 의존성 그래프 매핑과 수직 슬라이싱 방법은 `planning-and-task-breakdown`을 따르십시오. 그것이 정본입니다. 위 항목은 가벼운 요약이며, 둘이 어긋나면 `planning-and-task-breakdown`이 우선합니다.
>
> **출력 관례:** 계획은 `tasks/plan.md`에 저장하고, 작업 목록은 `planning-and-task-breakdown`이 정의한 작업 목록 대상(기본값 `tasks/todo.md`, 프로젝트가 외부 트래커를 지정할 수도 있음)에 기록합니다. `tasks/`가 없으면 만듭니다. 하위 명령(`/build` 등)은 이 기본값을 기대합니다.

계획은 검토 가능해야 합니다. 사람이 읽고 "그래요, 올바른 접근입니다" 또는 "아니요, X를 바꿔 주세요"라고 말할 수 있어야 합니다.

### 3단계: 작업(Tasks)

계획을 개별적으로 구현 가능한 작업으로 나눕니다.

- 각 작업은 한 번의 집중된 세션에서 끝낼 수 있어야 합니다
- 각 작업에는 명시적인 인수 기준이 있습니다
- 각 작업에는 검증 단계(테스트, 빌드, 수동 확인)가 포함됩니다
- 작업은 체감하는 중요도가 아니라 의존성 순서로 배열합니다
- 어떤 작업도 약 5개를 넘는 파일의 변경을 요구해서는 안 됩니다

> 작업 크기 산정과 의존성 순서 배열의 전체 방법은 `planning-and-task-breakdown`을 따르십시오. 그것이 정본입니다. 아래 템플릿은 가벼운 인라인 형태이며, 둘이 어긋나면 `planning-and-task-breakdown`이 우선합니다.

**작업 템플릿:**
```markdown
- [ ] Task: [Description]
  - Acceptance: [What must be true when done]
  - Verify: [How to confirm — test command, build, manual check]
  - Files: [Which files will be touched]
```

### 4단계: 구현(Implement)

`skills/incremental-implementation/SKILL.md`(`incremental-implementation`)와 `skills/test-driven-development/SKILL.md`(`test-driven-development`)를 따라 작업을 한 번에 하나씩 실행합니다. 에이전트에 명세 전체를 퍼붓는 대신, `skills/context-engineering/SKILL.md`(`context-engineering`)를 사용해 각 단계에서 알맞은 명세 섹션과 소스 파일을 불러옵니다.

## 명세를 살아 있게 유지하기

명세는 한 번 만들고 끝나는 산출물이 아니라 살아 있는 문서입니다.

- **결정이 바뀌면 갱신하십시오** — 데이터 모델을 바꿔야 한다는 걸 발견하면, 먼저 명세를 갱신하고 그다음에 구현합니다.
- **범위가 바뀌면 갱신하십시오** — 추가되거나 잘린 기능은 명세에 반영되어야 합니다.
- **명세를 커밋하십시오** — 명세는 코드와 함께 버전 관리에 속합니다.
- **PR에서 명세를 참조하십시오** — 각 PR이 구현하는 명세 섹션으로 링크를 겁니다.

## 명세의 진화: V1 범위 설정과 후속 변경

명세는 작업의 한 버전을 기술합니다. 새 아이디어와 출시 후 변경은 명세를 확장하지 않고 그 뒤에 줄을 섭니다.

### 버전마다 범위를 명시적으로 정하기

명세가 기술하는 버전을 제목에 표시합니다(`# Spec: Invoice Pipeline — V1`). 출시된 변경분을 다시 접어 넣을 때는 버전을 올립니다. 라벨은 항상 명세가 시스템의 어느 버전을 기술하는지 알려 주며, "그건 V2 아이디어다"를 구현 도중의 판단이 아니라 객관적인 결정으로 만듭니다.

명세 작성 중, 이번 버전에 들어가지 못할 아이디어는 **Out of Scope (Deferred)** 아래에 둡니다. 잃어버리지 않고 기록해 두는 것입니다. 이것이 V1의 경계를 집행 가능하게 만듭니다. 구현 중에는 명세의 요구사항에 없는 것은 모두 범위 밖이며, 같은 파일의 Deferred 아래에 적혀 있어도 마찬가지입니다. 구현 도중 아이디어가 떠오르면 Deferred 목록에 보관하고 계속 진행하십시오. 범위 재조정은 버전 사이에 하는 것이지 버전 도중에 하는 것이 아닙니다.

### 후속 변경에는 델타 명세를 쓰기

명세가 출시된 뒤 새로운 요구사항, 예컨대 저장 엔진 교체, 수동 단계를 OCR로 대체, 미뤄 둔 V2 항목의 승격이 생기면, 출시된 명세를 손으로 고치지 말고 작은 별도 명세를 만듭니다. 델타 명세는 바뀌는 것만 다룹니다.

```markdown
# Spec Delta: [Change Name]

Status: proposed

## Objective
[The change and why. Which deferred item or new requirement this implements.]

## Current Behavior
[What exists today — link the relevant section of the original spec.]

## New Behavior
[What will be true after the change.]

## Success Criteria
[Specific, testable conditions — including what must NOT change.]

## Boundaries
[Only deltas from the original spec's boundaries; everything else inherits.]
```

원본 옆에 저장하고(예: `SPEC.md` 옆의 `SPEC-postgres-migration.md`) 같은 관문 워크플로를 거칩니다. 사람의 검토, 그다음 계획, 작업, 구현입니다. 하위 명령들은 이 관례를 압니다. `/build auto`는 루트 수준의 `SPEC-<change>.md`를 후속 변경의 명세로 받아들이고, 깨끗한 기준선 검사에서 이를 계획 산출물로 취급합니다. 델타 명세 하나에 변경 하나만 담으십시오. 그래야 각 계획/구축 주기가 작고 검토 가능하게 유지됩니다.

변경이 출시된 뒤에는 그 결과를 원본 명세에 접어 넣어(명세를 살아 있게 유지하기에 따라) 원본이 존재하는 것에 대한 진실의 원천으로 남게 하고, 델타의 `Status:` 줄을 `Status: implemented`로 바꿔 델타가 구현되었음을 표시합니다. 원본 명세는 항상 현재 시스템을 기술하고, 델타 명세는 전환을 기술합니다.

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|---|---|
| "이건 간단하니 명세가 필요 없다" | 간단한 작업에 *긴* 명세는 필요 없지만 인수 기준은 여전히 필요합니다. 두 줄짜리 명세도 괜찮습니다. |
| "코드를 짠 뒤에 명세를 쓰겠다" | 그것은 명세가 아니라 문서화입니다. 명세의 가치는 코드 *이전에* 명확성을 강제하는 데 있습니다. |
| "명세는 우리를 느리게 한다" | 15분짜리 명세가 몇 시간의 재작업을 막습니다. 15분의 폭포수가 15시간의 디버깅보다 낫습니다. |
| "어차피 요구사항은 바뀔 것이다" | 그래서 명세가 살아 있는 문서인 것입니다. 낡은 명세도 없는 것보다는 낫습니다. |
| "사용자는 자기가 뭘 원하는지 안다" | 명확한 요청에도 암묵적 가정이 있습니다. 명세가 그 가정을 드러냅니다. |
| "이 아이디어는 좋으니 현재 명세에 넣겠다" | 구현 도중의 범위 확장이 V1이 늦어지는 이유입니다. Out of Scope (Deferred) 아래에 보관하십시오. 현재 주기를 넓히지 않고 기록은 해 둘 수 있습니다. |
| "이 기능에는 이미 명세가 있으니 변경에 맞게 고치면 된다" | 출시된 명세는 존재하는 것을 기술합니다. 델타 명세는 변경을 그 자체로 검토 가능하게 유지하며, 원본은 변경이 출시되기 전이 아니라 출시된 후에 갱신합니다. |
| "하나의 큰 기능일 뿐이다. 나누는 건 부담이다" | 인수 기준이 독립적으로 테스트 가능한 묶음들로 군집을 이룬다면, 단일체 명세는 모든 하위 작업이 계약 전체를 놓고 추론하도록 강제합니다. 열 줄짜리 기능 맵이 저렴한 대안입니다. |
| "계획 단계에서 분해하겠다" | 계획은 하나의 명세 안에서 작업을 나눕니다. 그때는 이미 지나치게 큰 산출물이 존재합니다. 모듈 경계와 의존 방향은 명세를 쓴 뒤가 아니라 쓰기 전에 정해야 합니다. |

## 위험 신호(Red Flags)

- 서면 요구사항이 전혀 없이 코드를 쓰기 시작함
- "완료"가 무엇을 뜻하는지 명확히 하기 전에 "그냥 만들기 시작할까요?"라고 물음
- 어떤 명세나 작업 목록에도 언급되지 않은 기능을 구현함
- 아키텍처 결정을 문서화하지 않고 내림
- "무엇을 만들어야 할지 뻔하다"며 명세를 건너뜀
- 새 아이디어가 곧바로 명세에 쓰이면서 구현 도중 V1 요구사항이 늘어남
- "이미 명세가 있다"며 변경에 대한 명세 없이 출시된 기능을 바꿈
- 같은 턴에 명세를 쓰고 계획이나 코드를 시작함
- 요구사항이 독립적으로 테스트 가능한 여러 기능에 걸쳐 있는 하나의 명세
- 사전에 승인된 기능 맵이 없어서 모듈 경계나 구축 순서가 구현 중에 암묵적으로 정해짐

## 검증

구현으로 넘어가기 전에 확인합니다.

- [ ] 명세가 여섯 가지 핵심 영역을 모두 다룬다(전체 명세 기준. 델타 명세는 변경이 영향을 미치는 영역만, 최소한 목표, 성공 기준, 경계의 델타를 다루고 나머지는 원본에서 상속한다)
- [ ] 사람이 명세를 검토하고 승인했다
- [ ] 명세를 저장한 뒤 턴이 끝났다. 승인은 이후 턴에서 이루어졌다
- [ ] 성공 기준이 구체적이고 테스트 가능하다
- [ ] 경계(항상 할 것/먼저 물어볼 것/절대 하지 말 것)가 정의되어 있다
- [ ] 명세가 저장소의 파일로 저장되어 있다
- [ ] 이번 버전에서 잘린 아이디어가 조용히 버려지거나 조용히 포함되지 않고 Out of Scope (Deferred) 아래에 기록되어 있다
- [ ] 출시된 명세에 대한 변경이라면, 원본을 다시 쓴 것이 아니라 원본을 참조하는 델타 명세다
- [ ] 요청이 독립적으로 테스트 가능한 여러 기능을 묶고 있다면, 어떤 모듈 명세도 쓰기 전에 기능 맵(모듈 id, 의존 방향, 구축 순서)이 승인되었다
- [ ] 모든 모듈 명세가 승인된 맵의 모듈 id로 추적된다
