# 하드닝 패턴

`security-and-hardening` 스킬을 위한 코드 패턴과 판단 보조 자료입니다. 스킬이 각 규칙을 말하고, 이 파일은 그 규칙의 구체적인 구현 하나를 보여 줍니다. 해당 코드를 다루게 될 때 필요한 절을 여십시오. 처음부터 끝까지 읽도록 만든 문서가 아닙니다.

공유 체크리스트(위협 모델링, 커밋 전 점검, 보안 헤더, CORS, 패키지 매니저 매트릭스, 설치 스크립트 관문, OWASP 빠른 참조 표)는 `../references/shared/security-checklist.md`에 있습니다.

## OWASP Top 10 예방 패턴

이것은 순위가 아니라 예방 패턴입니다. 2021년 순서는 `../references/shared/security-checklist.md#owasp-top-10-quick-reference`의 빠른 참조 표를 보십시오.

### 인젝션

```typescript
// BAD: 문자열 연결로 인한 SQL 인젝션
const query = `SELECT * FROM users WHERE id = '${userId}'`;

// GOOD: 매개변수화된 쿼리
const user = await db.query('SELECT * FROM users WHERE id = $1', [userId]);

// GOOD: 매개변수화된 입력을 쓰는 ORM
const user = await prisma.user.findUnique({ where: { id: userId } });
```

### 취약한 인증

```typescript
// 비밀번호 해싱
import { hash, compare } from 'bcrypt';

const SALT_ROUNDS = 12;
const hashedPassword = await hash(plaintext, SALT_ROUNDS);
const isValid = await compare(plaintext, hashedPassword);

// 세션 관리
const SESSION_SECRET = process.env.SESSION_SECRET;  // 코드가 아니라 환경 변수에서 가져옴
if (!SESSION_SECRET) throw new Error('SESSION_SECRET not configured');
app.use(session({
  secret: SESSION_SECRET,
  resave: false,
  saveUninitialized: false,
  cookie: {
    httpOnly: true,     // JavaScript로 접근 불가
    secure: true,       // HTTPS 전용
    sameSite: 'lax',    // CSRF 방어
    maxAge: 24 * 60 * 60 * 1000,  // 24시간
  },
}));
```

### 크로스 사이트 스크립팅(XSS)

```typescript
// BAD: 사용자 입력을 HTML로 렌더링
element.innerHTML = userInput;

// GOOD: 프레임워크의 자동 이스케이프를 사용 (React는 기본으로 이렇게 동작)
return <div>{userInput}</div>;

// HTML을 꼭 렌더링해야 한다면 먼저 정화(sanitize)
import DOMPurify from 'dompurify';
const clean = DOMPurify.sanitize(userInput);
```

### 취약한 접근 제어

```typescript
// 인증(authentication)만이 아니라 권한 부여(authorization)도 항상 확인
app.patch('/api/tasks/:id', authenticate, async (req, res) => {
  const task = await taskService.findById(req.params.id);
  if (!task) {
    return res.status(404).json({
      error: { code: 'NOT_FOUND', message: 'Task not found' }
    });
  }

  // 인증된 사용자가 이 리소스의 소유자인지 확인
  if (task.ownerId !== req.user.id) {
    return res.status(403).json({
      error: { code: 'FORBIDDEN', message: 'Not authorized to modify this task' }
    });
  }

  // 업데이트 진행
  const updated = await taskService.update(req.params.id, req.body);
  return res.json(updated);
});
```

### 보안 설정 오류

```typescript
// 보안 헤더 (Express에서는 helmet 사용)
import helmet from 'helmet';
app.use(helmet());

// 콘텐츠 보안 정책(CSP)
app.use(helmet.contentSecurityPolicy({
  directives: {
    defaultSrc: ["'self'"],
    scriptSrc: ["'self'"],
    styleSrc: ["'self'", "'unsafe-inline'"],  // 가능하면 더 엄격하게
    imgSrc: ["'self'", 'data:', 'https:'],
    connectSrc: ["'self'"],
  },
}));

// CORS — 알려진 출처로 제한
app.use(cors({
  origin: process.env.ALLOWED_ORIGINS?.split(',') || 'http://localhost:3000',
  credentials: true,
}));
```

### 민감 데이터 노출

```typescript
// API 응답에 민감한 필드를 절대 반환하지 않음
function sanitizeUser(user: UserRecord): PublicUser {
  const { passwordHash, resetToken, ...publicFields } = user;
  return publicFields;
}

// 비밀 값에는 환경 변수 사용
const API_KEY = process.env.STRIPE_API_KEY;
if (!API_KEY) throw new Error('STRIPE_API_KEY not configured');
```

### 서버 측 요청 위조(SSRF)

서버가 사용자가 영향을 준 URL(웹훅, "URL에서 가져오기", 이미지 프록시, 링크 미리보기)을 가져올 때마다, 공격자는 그것을 내부 서비스(클라우드 메타데이터, `localhost`, 사설 IP)로 향하게 할 수 있습니다.

**불완전한 예시 — URL 사전 검증뿐.** 아래 검사는 검증 시점에 허용되지 않은 URL과 주소를 거부하지만, 이후의 연결을 그 주소에 묶어 두지는 않습니다. 이것을 완전한 SSRF 방어로 복사해 쓰지 마십시오.

```typescript
// BAD: 사용자가 준 것을 그대로 fetch
await fetch(req.body.webhookUrl);

// PARTIAL: 스킴 + 호스트를 허용 목록으로 제한하고, 연결 전에 사설/예약 IP를 거부
import { lookup } from 'node:dns/promises';
import ipaddr from 'ipaddr.js';

const ALLOWED_HOSTS = new Set(['hooks.example.com']);

async function prevalidateUrl(raw: string): Promise<URL> {
  const url = new URL(raw);
  if (url.protocol !== 'https:') throw new Error('https only');
  if (!ALLOWED_HOSTS.has(url.hostname)) throw new Error('host not allowed');
  // 모든 레코드를 조회. 사설/예약 주소가 하나라도 있으면 검사 실패.
  const addrs = await lookup(url.hostname, { all: true });
  if (addrs.some((a) => ipaddr.parse(a.address).range() !== 'unicast')) {
    throw new Error('private/reserved IP');
  }
  return url;
}

// INCOMPLETE: fetch가 DNS를 다시 조회하므로 검사한 주소가 고정(pin)되지 않음.
await fetch(await prevalidateUrl(req.body.webhookUrl), { redirect: 'error' });
```

`range() !== 'unicast'` 검사는 IPv4와 IPv6에 걸쳐 루프백, 링크 로컬 `169.254.169.254`(클라우드 메타데이터, SSRF의 1순위 표적), 사설 주소, 고유 로컬(unique-local) 대역을 다룹니다.

**신뢰할 수 없는 URL에 이것을 쓰기 전에 검사와 연결 사이의 간극을 닫으십시오.** TTL이 짧은 레코드를 쓰는 공격자는 검증과 연결 사이에 내부 IP로 다시 바인딩(rebind)할 수 있습니다. 검증된 주소로만 연결하는 HTTP 전송 계층을 쓰거나, 연결 시점에 목적지 정책을 강제하는 필터링 전송 계층을 쓰십시오. HTTP `Host` 헤더, TLS SNI, 인증서 검증에는 원래의 호스트 이름을 유지하고, 리다이렉트는 계속 꺼 두며, 재시도와 대체 연결에도 같은 정책을 강제하십시오. [OWASP SSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html#domain-name)를 참조하십시오.

## 입력 검증 패턴

### 경계에서의 스키마 검증

```typescript
import { z } from 'zod';

const CreateTaskSchema = z.object({
  title: z.string().max(200).trim().min(1),
  description: z.string().max(2000).optional(),
  priority: z.enum(['low', 'medium', 'high']).default('medium'),
  dueDate: z.string().datetime().optional(),
});

// 라우트 핸들러에서 검증
app.post('/api/tasks', async (req, res) => {
  const result = CreateTaskSchema.safeParse(req.body);
  if (!result.success) {
    return res.status(422).json({
      error: {
        code: 'VALIDATION_ERROR',
        message: 'Invalid input',
        details: result.error.flatten(),
      },
    });
  }
  // 이제 result.data는 타입이 지정되고 검증되었음
  const task = await taskService.create(result.data);
  return res.status(201).json(task);
});
```

### 파일 업로드 안전성

```typescript
// 파일 형식과 크기를 제한
const ALLOWED_TYPES = ['image/jpeg', 'image/png', 'image/webp'];
const MAX_SIZE = 5 * 1024 * 1024; // 5MB

function validateUpload(file: UploadedFile) {
  if (!ALLOWED_TYPES.includes(file.mimetype)) {
    throw new ValidationError('File type not allowed');
  }
  if (file.size > MAX_SIZE) {
    throw new ValidationError('File too large (max 5MB)');
  }
  // 파일 확장자를 믿지 말 것 — 중요하다면 매직 바이트를 확인
}
```

### 파생된 경로에 대한 파괴적 작업

삭제, 이동, 덮어쓰기는 그 대상을 가리키는 값만큼만 안전합니다. 그 값을 커널, 작업 페이로드, 형제 서비스에서 읽었다는 것은 그 값이 *어디서 도착했는지*를 증명할 뿐 *누가 썼는지*를 증명하지 않습니다. 다른 프로세스의 명령줄은 폼 필드만큼이나 공격자가 통제할 수 있습니다. 형태 검사("절대 경로이며 최소 한 디렉터리 깊이")는 올바른 형식임을 증명할 뿐인데도 권한 부여로 오해되곤 합니다. 정리 루틴이 잎(leaf)이 아니라 루트를 지워 버리는 것이 이렇게 해서 일어납니다.

파괴적 호출 전에 세 가지를 모두 요구하십시오. 첫째, 해석된 대상이 **허용 목록에 있는 루트** 아래에 있어야 합니다(심볼릭 링크를 해석한 뒤에 비교하고 원시 문자열로 비교하지 않습니다). 둘째, 그 루트보다 최소 한 단계 **아래**에 있어야 하므로 루트가 대상 자체가 되는 일은 없습니다. 셋째, **자기 것이라는 증거**를 갖고 있어야 하며, 이는 작업 전에, 그리고 그것을 없애는 어떤 해체 작업보다 먼저 읽어야 합니다. 그러지 않으면 "없음"과 "내 것이 아님"을 구별할 수 없습니다. 거부할 때는 거부한 대상을 로그에 남기고 멈추십시오. 더 넓은 기본 경로로 대체하는 정리 작업이 바로 이것이 막으려는 실패입니다. 실제 예시는 `../references/shared/security-checklist.md#destructive-path-operations`에 있습니다.

이 검사는 실제보다 강해 보이므로 한계가 두 가지 있습니다. 트리 안의 표식은 자기 증명입니다. 거기에 쓸 수 있는 것은 무엇이든 표식도 쓸 수 있으므로, 기대하는 소유자는 인증된 상태에서 와야 하고 표식은 무결성 보호(제한적인 소유권 또는 MAC)를 갖춘 뒤에야 권한 부여로 인정됩니다. 또 경로를 해석한 다음 그 *이름*으로 작업하는 것은 신뢰할 수 없는 프로세스가 상위 디렉터리를 바꿔치기할 수 있는 곳이라면 어디서든 검사 시점/사용 시점(check/use) 경쟁 상태입니다. 공유 볼륨에서는 대상을 디스크립터로 붙잡고 심볼릭 링크를 따라가지 않으며 루트 아래로 한정되는 작업을 쓰거나, 계층이 그 동안 바뀔 수 없도록 보장하십시오.

## 의존성 감사 선별

패키지 매니저의 감사는 알려진 권고를 보고할 뿐이며 패키지가 신뢰할 만하다거나 취약한 코드에 도달할 수 있다는 것을 증명하지 않습니다. 다음 결정 트리를 쓰십시오.

```
The native package-manager audit reports a vulnerability
├── Severity: critical or high
│   ├── Is the vulnerable code reachable in runtime, build, test, or deployment paths?
│   │   ├── YES --> Fix immediately (update, patch, or replace the dependency)
│   │   └── NO (confirmed unused across those paths) --> Fix soon, but not a blocker
│   └── Is a fix available?
│       ├── YES --> Update to the patched version
│       └── NO --> Check for workarounds, consider replacing the dependency, or add to allowlist with a review date
├── Severity: moderate
│   ├── Reachable in production? --> Fix in the next release cycle
│   └── Dev-only? --> Fix when convenient, track in backlog
└── Severity: low
    └── Track and fix during regular dependency updates
```

**핵심 질문:**
- 취약한 함수가 실제로 당신의 코드 경로에서 호출됩니까?
- 그 의존성은 런타임 의존성입니까, 개발 전용입니까?
- 배포 맥락을 고려할 때 그 취약점을 악용할 수 있습니까? (예: 클라이언트 전용 앱의 서버 측 취약점)

수정을 미룰 때는 이유를 문서화하고 검토 날짜를 정하십시오.

## 요청 속도 제한(Rate Limiting)

```typescript
import rateLimit from 'express-rate-limit';

// 일반 API 속도 제한
app.use('/api/', rateLimit({
  windowMs: 15 * 60 * 1000, // 15분
  max: 100,                   // 윈도우당 요청 100건
  standardHeaders: true,
  legacyHeaders: false,
}));

// 인증 엔드포인트에는 더 엄격한 제한
app.use('/api/auth/', rateLimit({
  windowMs: 15 * 60 * 1000,
  max: 10,  // 15분당 10회 시도
}));
```

**프로세스가 둘 이상이 되면 공유 저장소에서 세십시오.** `express-rate-limit`은 기본적으로 카운터를 프로세스 메모리에 보관합니다. 로드 밸런서 뒤에서는 인스턴스마다 자기 카운트를 가지므로 실효 한도는 `max × 인스턴스 수`가 됩니다. 서버리스나 엣지 런타임에서는 새 호출이 0에서 시작하므로 위의 인증 한도는 한 번도 작동하지 않을 수 있습니다. 공유 `store`(`rate-limit-redis`를 통한 Redis)를 넘기거나, 오래 유지되는 TCP 연결이 통하지 않는 곳에서도 동작하는 HTTP 기반 제한기(예: `@upstash/ratelimit`)를 쓰십시오.

```typescript
import { Ratelimit } from '@upstash/ratelimit';
import { Redis } from '@upstash/redis';

const authLimiter = new Ratelimit({
  redis: Redis.fromEnv(),                       // UPSTASH_REDIS_REST_URL + _TOKEN
  limiter: Ratelimit.slidingWindow(10, '15 m'), // 모든 인스턴스에 걸쳐 15분당 10회 시도
});
const { success } = await authLimiter.limit(`login:${req.ip}`);
if (!success) return res.status(429).end();
```

## 비밀 값 관리

```
.env files:
  ├── .env.example  → Committed (template with placeholder values)
  ├── .env          → NOT committed (contains real secrets)
  └── .env.local    → NOT committed (local overrides)

.gitignore must include:
  .env
  .env.local
  .env.*.local
  *.pem
  *.key
```

**커밋 전에 항상 확인하십시오:**
```bash
# 실수로 스테이징된 비밀 값이 있는지 확인 — 스테이징된 diff가 일치하는 파일의
# 이름만 출력하므로 원시 값이 터미널 출력이나 에이전트 도구 로그에 남지 않는다.
# 출력이 있으면 커밋하기 전에 해당 파일을 검토할 것.
git diff --cached -i -G'password|secret|api_key|token' --name-only
```

**비밀 값이 한 번이라도 커밋되었다면 교체(rotate)하십시오.** 해당 줄을 지우거나 이력을 다시 쓰는 것으로는 충분하지 않습니다. 원격 저장소에 닿는 순간 유출된 것으로 간주하십시오. 먼저 키를 폐기하고 다시 발급한 뒤에 이력에서 제거하십시오.

## 데이터 분류

나중에 내보내기와 삭제 요청이 해당 데이터를 찾을 수 있도록, 필드를 추가할 때 개인 데이터를 분류하십시오.

| 분류 | 예시 | 처리 |
|---|---|---|
| **비개인** | 집계, 익명화된 횟수 | 일반 처리 |
| **개인(PII)** | 이름, 이메일, IP, 기기/사용자 ID | 최소화, 접근 제어, 내보내기/삭제에 포함 |
| **민감** | 건강, 금융, 위치, 생체 정보, 정부 발급 ID, 미성년자에 관한 모든 것 | 수집에 추가 근거 필요, 더 엄격한 접근, 대개 암호화 + 감사 로깅 |

## LLM 출력 처리

```typescript
// BAD: 모델 출력을 명령이나 마크업으로 신뢰
const sql = await llm.generate(`Write SQL for: ${userQuestion}`);
await db.query(sql);                                   // 임의 쿼리 실행
container.innerHTML = await llm.reply(userMessage);   // 모델을 통한 저장형 XSS

// GOOD: 모델 출력은 데이터 — 방어적으로 파싱한 뒤 검증하고, 그다음 인코딩
let intent;
try {
  intent = CommandSchema.parse(JSON.parse(await llm.replyJson(userMessage)));
} catch {
  throw new ValidationError('unexpected model output'); // JSON.parse 또는 스키마 검증 실패
}
await runAllowlistedAction(intent.action, intent.params);
container.textContent = await llm.reply(userMessage);
```
