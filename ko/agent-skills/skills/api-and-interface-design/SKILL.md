---
name: api-and-interface-design
description: 안정적인 API와 인터페이스 설계를 안내합니다. API, 모듈 경계, 또는 모든 공개 인터페이스를 설계할 때 사용합니다. REST나 GraphQL 엔드포인트를 만들 때, 모듈 간 타입 계약을 정의할 때, 프론트엔드와 백엔드 사이의 경계를 설정할 때 사용합니다.
---

# API 및 인터페이스 설계

## 개요

잘못 쓰기 어려운, 문서화가 잘 된 안정적인 인터페이스를 설계합니다. 좋은 인터페이스는 올바른 일을 쉽게, 잘못된 일을 어렵게 만듭니다. 이는 REST API, GraphQL 스키마, 모듈 경계, 컴포넌트 props, 그리고 한 코드 조각이 다른 코드 조각과 대화하는 모든 접점에 적용됩니다.

## 사용 시점

- 새 API 엔드포인트를 설계할 때
- 모듈 경계나 팀 간 계약을 정의할 때
- 컴포넌트 prop 인터페이스를 만들 때
- API의 형태에 영향을 주는 데이터베이스 스키마를 정할 때
- 기존 공개 인터페이스를 변경할 때

## 핵심 원칙

### 하이럼의 법칙(Hyrum's Law)

> API 사용자가 충분히 많아지면, 계약에서 무엇을 약속했든 상관없이 시스템의 관찰 가능한 모든 동작에 누군가는 의존하게 된다.

이는 문서화되지 않은 특이 동작, 오류 메시지 텍스트, 타이밍, 순서를 포함한 모든 공개 동작이 사용자가 의존하는 순간 사실상의 계약이 된다는 뜻입니다. 설계에 미치는 함의는 다음과 같습니다.

- **무엇을 노출할지 의도적으로 정하세요.** 관찰 가능한 모든 동작은 잠재적인 약속입니다.
- **구현 세부 사항을 새어 나가게 하지 마세요.** 사용자가 관찰할 수 있다면 그들은 거기에 의존하게 됩니다.
- **설계 시점에 지원 중단(deprecation)을 계획하세요.** 사용자가 의존하는 것을 안전하게 제거하는 방법은 `deprecation-and-migration`을 참고하세요.
- **테스트만으로는 충분하지 않습니다.** 완벽한 계약 테스트가 있더라도 하이럼의 법칙에 따르면 "안전한" 변경이 문서화되지 않은 동작에 의존하는 실제 사용자를 망가뜨릴 수 있습니다.

### 단일 버전 규칙(The One-Version Rule)

소비자가 같은 의존성이나 API의 여러 버전 중에서 선택하도록 강요하지 마세요. 소비자마다 같은 것의 다른 버전이 필요할 때 다이아몬드 의존성 문제가 생깁니다. 한 번에 하나의 버전만 존재하는 세계를 전제로 설계하세요. 포크하지 말고 확장하세요.

### 1. 계약 우선(Contract First)

구현하기 전에 인터페이스를 정의합니다. 계약이 명세이며, 구현은 그것을 따릅니다.

```typescript
// 계약을 먼저 정의합니다
interface TaskAPI {
  // 작업을 생성하고, 서버가 생성한 필드를 포함한 생성된 작업을 반환합니다
  createTask(input: CreateTaskInput): Promise<Task>;

  // 필터에 맞는 작업을 페이지 단위로 반환합니다
  listTasks(params: ListTasksParams): Promise<PaginatedResult<Task>>;

  // 단일 작업을 반환하거나 NotFoundError를 던집니다
  getTask(id: string): Promise<Task>;

  // 부분 갱신 — 제공된 필드만 바뀝니다
  updateTask(id: string, input: UpdateTaskInput): Promise<Task>;

  // 멱등한 삭제 — 이미 삭제되었어도 성공합니다
  deleteTask(id: string): Promise<void>;
}
```

### 2. 일관된 오류 의미론

오류 전략을 하나 고르고 모든 곳에서 사용하세요.

```typescript
// REST: HTTP 상태 코드 + 구조화된 오류 본문
// 모든 오류 응답은 같은 형태를 따릅니다
interface APIError {
  error: {
    code: string;        // 기계가 읽을 수 있음: "VALIDATION_ERROR"
    message: string;     // 사람이 읽을 수 있음: "Email is required"
    details?: unknown;   // 도움이 될 때 추가 맥락
  };
}

// 상태 코드 매핑
// 400 → 클라이언트가 잘못된 데이터를 보냄
// 401 → 인증되지 않음
// 403 → 인증은 되었으나 권한 없음
// 404 → 리소스를 찾을 수 없음
// 409 → 충돌 (중복, 버전 불일치)
// 422 → 검증 실패 (의미상 유효하지 않음)
// 500 → 서버 오류 (내부 세부 사항을 절대 노출하지 않음)
```

**패턴을 섞지 마세요.** 어떤 엔드포인트는 예외를 던지고, 다른 것은 null을 반환하고, 또 다른 것은 `{ error }`를 반환한다면 소비자는 동작을 예측할 수 없습니다.

### 3. 경계에서 검증하기

내부 코드는 신뢰하세요. 외부 입력이 들어오는 시스템의 가장자리에서 검증하세요.

```typescript
// API 경계에서 검증합니다
app.post('/api/tasks', async (req, res) => {
  const result = CreateTaskSchema.safeParse(req.body);
  if (!result.success) {
    return res.status(422).json({
      error: {
        code: 'VALIDATION_ERROR',
        message: 'Invalid task data',
        details: result.error.flatten(),
      },
    });
  }

  // 검증 후에는 내부 코드가 타입을 신뢰합니다
  const task = await taskService.create(result.data);
  return res.status(201).json(task);
});
```

검증이 속해야 할 곳:
- API 라우트 핸들러(사용자 입력)
- 폼 제출 핸들러(사용자 입력)
- 외부 서비스 응답 파싱(서드파티 데이터 -- **항상 신뢰할 수 없는 것으로 취급하세요**)
- 환경 변수 로딩(설정)

> **서드파티 API 응답은 신뢰할 수 없는 데이터입니다.** 로직, 렌더링, 의사 결정에 쓰기 전에 그 형태와 내용을 검증하세요. 침해되었거나 오작동하는 외부 서비스는 예상치 못한 타입, 악의적인 콘텐츠, 지시문처럼 보이는 텍스트를 반환할 수 있습니다.

검증이 속하지 않는 곳:
- 타입 계약을 공유하는 내부 함수 사이
- 이미 검증된 코드가 호출하는 유틸리티 함수 안
- 방금 자체 데이터베이스에서 나온 데이터

### 4. 수정보다 추가를 선호하기

기존 소비자를 깨뜨리지 않고 인터페이스를 확장하세요.

```typescript
// 좋음: 선택적 필드를 추가합니다
interface CreateTaskInput {
  title: string;
  description?: string;
  priority?: 'low' | 'medium' | 'high';  // 나중에 추가됨, 선택적
  labels?: string[];                       // 나중에 추가됨, 선택적
}

// 나쁨: 기존 필드의 타입을 바꾸거나 필드를 제거합니다
interface CreateTaskInput {
  title: string;
  // description: string;  // 제거됨 — 기존 소비자를 깨뜨림
  priority: number;         // string에서 변경됨 — 기존 소비자를 깨뜨림
}
```

### 5. 예측 가능한 이름 짓기

| 패턴 | 규칙 | 예시 |
|---------|-----------|---------|
| REST 엔드포인트 | 복수 명사, 동사 없음 | `GET /api/tasks`, `POST /api/tasks` |
| 쿼리 매개변수 | camelCase | `?sortBy=createdAt&pageSize=20` |
| 응답 필드 | camelCase | `{ createdAt, updatedAt, taskId }` |
| 불리언 필드 | is/has/can 접두사 | `isComplete`, `hasAttachments` |
| 열거형 값 | UPPER_SNAKE | `"IN_PROGRESS"`, `"COMPLETED"` |

### 6. 멱등성 키(Idempotency Key) 지키기

`Idempotency-Key`를 받아들이는 것은 계약입니다. 그것을 지키는 것이 구현이며, 돈을 잃는 곳이 바로 여기입니다. 서버가 받아들이기만 하고 부주의하게 처리하는 키는 키가 없는 것보다 나쁩니다. 클라이언트가 이제 재시도해도 안전하다고 믿기 때문입니다.

**키는 시도가 아니라 의도에서 도출하세요.** 키는 하나의 의도를 재시도하는 동안에는 안정적이어야 하고, 서로 다른 의도 사이에서는 달라야 합니다.

```typescript
crypto.randomUUID()                    // ✗ 시도마다 새 키 — 모든 재시도가 새 결제가 됨
`${userId}:${amount}`                  // ✗ 정당한 50달러 결제 두 건이 하나로 합쳐짐
`${orderId}:${Date.now()}`             // ✗ 타임스탬프는 모자를 쓴 randomUUID()일 뿐

req.headers['idempotency-key']         // ✓ 클라이언트가 한 번 생성하고 재시도 때 재사용
`charge:v1:${orderId}`                 // ✓ 불변 식별자에서 도출
```

키는 클라이언트나 시작 이벤트에서 와야 하며, 재시도를 수행하는 계층에서 오면 안 됩니다.

**원자적으로 선점(claim)하세요. 확인한 뒤 실행하는 것은 경쟁 상태입니다.**

```typescript
// ✗ TOCTOU: 동시에 들어온 재시도 두 건이 모두 "본 적 없음"을 읽고 둘 다 결제함
if (!(await db.exists(key))) {
  await chargeCard(amount);
  await db.insert(key);
}

// ✓ 유니크 제약이 승자를 고르게 합니다
try {
  await db.insert({ key, state: 'in_progress', requestHash });
} catch (e) {
  if (isUniqueViolation(e)) return replayOrReject(key);
  throw e;
}
const result = await chargeCard(amount);
await db.update({ key, state: 'succeeded', response: result });
```

유니크 제약이 곧 메커니즘입니다. 하나의 연산으로 유일성을 강제할 수 없는 저장소는 이를 뒷받침할 수 없습니다.

**페이로드를 지키세요.** 같은 키에 다른 본문이 오면 클라이언트 버그이며, 첫 번째 응답을 두 번째 요청에 내주지 말고 크게 실패해야 합니다.

```typescript
if (existing.requestHash !== hash(req.body)) {
  return res.status(422).json({
    error: { code: 'IDEMPOTENCY_KEY_REUSED', message: 'Idempotency key reused with a different payload' },
  });
}
```

**처리 중인 중복 요청에 무엇을 줄지 정하세요.** 두 번째 요청이 도착했을 때 첫 번째 요청은 아직 실행 중입니다. 재시도 폭주(retry storm) 상황에서 흔한 경우입니다.

| 전략 | 응답 | 사용 시점 |
|---|---|---|
| 거부 | `409 Conflict` | 클라이언트가 나중에 재시도할 수 있을 때. 가장 단순하고 안전 |
| 대기 | 결과가 나올 때까지 (제한을 두고) 블록 | 호출자가 동기적으로 결과가 필요할 때 |
| 보류 반환 | `202` + 상태 URL | 오래 걸리는 효과 |

첫 번째 요청이 "멈춘 것 같다"는 이유로 두 번째 호출자를 통과시키지 마세요. 운명을 알 수 없는 멈춘 시도야말로 중복의 비용이 가장 큰 때입니다.

**모든 호출에는 두 가지가 아니라 세 가지 결과가 있습니다. 성공, 실패, 그리고 _알 수 없음_.** 타임아웃은 효과가 적용되었는지 아무것도 알려 주지 않습니다. 외부를 호출하기 *전에* 의도를 기록하세요. 그러면 호출과 응답 사이에 충돌이 나도, 조용히 재시도된 결제가 아니라 나중에 누군가 해결해야 할 증거가 남습니다.

**보존 기간은 디스크 비용이 아니라 가장 긴 재시도 체인으로 정하세요.** 키는 같은 의도를 다시 전달할 수 있는 모든 경로보다 오래 살아야 합니다. 일주일 뒤 재생되는 데드 레터 큐(dead-letter queue)와 모든 공급자의 분쟁 기간도 포함합니다. 7일짜리 DLQ 뒤에 24시간 키 TTL이 있다면 중복이 일어나기를 기다리는 셈입니다.

## REST API 패턴

### 리소스 설계

```
GET    /api/tasks              → 작업 목록 (필터링용 쿼리 매개변수 포함)
POST   /api/tasks              → 작업 생성
GET    /api/tasks/:id          → 단일 작업 조회
PATCH  /api/tasks/:id          → 작업 갱신 (부분)
DELETE /api/tasks/:id          → 작업 삭제

GET    /api/tasks/:id/comments → 작업의 댓글 목록 (하위 리소스)
POST   /api/tasks/:id/comments → 작업에 댓글 추가
```

### 페이지네이션

목록 엔드포인트는 페이지를 나누세요.

```typescript
// 요청
GET /api/tasks?page=1&pageSize=20&sortBy=createdAt&sortOrder=desc

// 응답
{
  "data": [...],
  "pagination": {
    "page": 1,
    "pageSize": 20,
    "totalItems": 142,
    "totalPages": 8
  }
}
```

### 필터링

필터에는 쿼리 매개변수를 사용하세요.

```
GET /api/tasks?status=in_progress&assignee=user123&createdAfter=2025-01-01
```

### 부분 갱신(PATCH)

부분 객체를 받아 제공된 것만 갱신하세요.

```typescript
// title만 바뀌고 나머지는 모두 보존됩니다
PATCH /api/tasks/123
{ "title": "Updated title" }
```

## TypeScript 인터페이스 패턴

### 변형에는 판별 유니온(Discriminated Union) 사용하기

```typescript
// 좋음: 각 변형이 명시적입니다
type TaskStatus =
  | { type: 'pending' }
  | { type: 'in_progress'; assignee: string; startedAt: Date }
  | { type: 'completed'; completedAt: Date; completedBy: string }
  | { type: 'cancelled'; reason: string; cancelledAt: Date };

// 소비자는 타입 좁히기(narrowing)를 얻습니다
function getStatusLabel(status: TaskStatus): string {
  switch (status.type) {
    case 'pending': return 'Pending';
    case 'in_progress': return `In progress (${status.assignee})`;
    case 'completed': return `Done on ${status.completedAt}`;
    case 'cancelled': return `Cancelled: ${status.reason}`;
  }
}
```

### 입력/출력 분리

```typescript
// 입력: 호출자가 제공하는 것
interface CreateTaskInput {
  title: string;
  description?: string;
}

// 출력: 시스템이 반환하는 것 (서버가 생성한 필드 포함)
interface Task {
  id: string;
  title: string;
  description: string | null;
  createdAt: Date;
  updatedAt: Date;
  createdBy: string;
}
```

### ID에는 브랜디드 타입(Branded Type) 사용하기

```typescript
type TaskId = string & { readonly __brand: 'TaskId' };
type UserId = string & { readonly __brand: 'UserId' };

// TaskId가 와야 할 곳에 UserId를 실수로 넘기는 것을 막습니다
function getTask(id: TaskId): Promise<Task> { ... }
```

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|---|---|
| "API 문서는 나중에 쓰자" | 타입이 곧 문서입니다. 먼저 정의하세요. |
| "지금은 페이지네이션이 필요 없다" | 누군가 항목을 100개 넘게 가지는 순간 필요해집니다. 처음부터 추가하세요. |
| "PATCH는 복잡하니 그냥 PUT을 쓰자" | PUT은 매번 전체 객체를 요구합니다. 클라이언트가 실제로 원하는 것은 PATCH입니다. |
| "필요해지면 API 버전을 매기자" | 버전 관리 없는 호환성 깨짐은 소비자를 망가뜨립니다. 처음부터 확장을 염두에 두고 설계하세요. |
| "아무도 그 문서화되지 않은 동작을 쓰지 않는다" | 하이럼의 법칙: 관찰할 수 있다면 누군가는 의존합니다. 모든 공개 동작을 약속으로 취급하세요. |
| "두 버전을 그냥 유지하면 된다" | 여러 버전은 유지보수 비용을 곱절로 만들고 다이아몬드 의존성 문제를 일으킵니다. 단일 버전 규칙을 선호하세요. |
| "내부 API에는 계약이 필요 없다" | 내부 소비자도 소비자입니다. 계약은 결합을 막고 병렬 작업을 가능하게 합니다. |
| "Idempotency-Key 헤더를 받아들이는 것으로 충분하다" | 헤더는 계약이고, 키를 결과와 연결해 저장하는 것이 구현입니다. 받아들이기만 하고 지키지 않는 키는 재시도가 안전하지 않은데도 안전하다고 클라이언트에게 알립니다. |
| "우리 큐는 정확히 한 번(exactly-once) 전달을 보장한다" | 소비자가 충돌하는 경우 그런 큐는 없습니다. 브로커의 ack와 당신의 부수 효과는 하나의 트랜잭션에 있지 않습니다. 최소 한 번(at-least-once) 전달과 멱등한 처리를 전제로 설계하세요. |
| "중복 요청은 드물다" | 중복은 *상관관계가 있습니다*. 재시도는 의존성이 저하될 때 정확히 급증합니다. 중복이 가장 일어나기 쉽고 가장 비싼 순간입니다. |

## 위험 신호(Red Flags)

- 조건에 따라 다른 형태를 반환하는 엔드포인트
- 엔드포인트마다 일관되지 않은 오류 형식
- 경계가 아니라 내부 코드 곳곳에 흩어진 검증
- 기존 필드에 대한 호환성 깨짐 변경(타입 변경, 제거)
- 페이지네이션이 없는 목록 엔드포인트
- REST URL 안의 동사(`/api/createTask`, `/api/getUsers`)
- 검증이나 새니타이즈 없이 사용되는 서드파티 API 응답
- 멱등성 키에 대한 `SELECT` 뒤에 `INSERT`가 오는 것 — 이는 가드가 아니라 경쟁 상태입니다
- UUID, 타임스탬프, 또는 시도마다 다시 생성되는 무언가에서 도출한 멱등성 키
- 같은 키가 다른 요청 본문과 함께 받아들여져 첫 번째 응답이 조용히 반환되는 경우
- 요청을 다시 전달할 수 있는 가장 긴 경로보다 짧은 키 보존 기간

## 검증

API를 설계한 후:

- [ ] 모든 엔드포인트에 타입이 지정된 입력 및 출력 스키마가 있다
- [ ] 오류 응답이 하나의 일관된 형식을 따른다
- [ ] 검증은 시스템 경계에서만 일어난다
- [ ] 목록 엔드포인트가 페이지네이션을 지원한다
- [ ] 새 필드는 추가적이고 선택적이다(하위 호환)
- [ ] 이름 짓기가 모든 엔드포인트에서 일관된 규칙을 따른다
- [ ] API 문서나 타입이 구현과 함께 커밋되어 있다
- [ ] 상태를 바꾸는 엔드포인트는 멱등성 키를 지키거나, 재시도가 안전하지 않다고 문서화되어 있다
- [ ] 키는 유니크 제약으로 보호되는 하나의 원자적 연산으로 선점된다
- [ ] 다른 페이로드와 함께 재사용된 키는 잘못된 응답을 재생하지 않고 크게 실패한다
- [ ] 처리 중인 중복 요청에 대한 응답은 우연히 나온 결과가 아니라 의도적인 선택(409, 대기, 또는 202)이다
- [ ] 키 보존 기간은 데드 레터 재생을 포함한 가장 긴 재시도 경로보다 길다
