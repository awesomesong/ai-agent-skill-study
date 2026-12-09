# 최적화 패턴

`performance-optimization` 스킬의 3단계에서 이름 붙인 안티패턴에 대한 실제 수정 예시입니다. 스킬은 규칙과 찾아야 할 특징을 서술하고, 이 파일은 구체적인 구현 하나를 보여 줍니다. 2단계에서 병목을 찾은 뒤 필요한 절만 엽니다. 처음부터 끝까지 읽도록 만든 문서가 아닙니다.

체크리스트, 측정 명령, TTFB 진단, 캐싱 읽기/쓰기 전략은 `../references/shared/performance-checklist.md`에 있습니다.

## N+1 쿼리 (백엔드)

```typescript
// 나쁨: N+1 — 작업마다 소유자를 조회하는 쿼리가 하나씩 나간다
const tasks = await db.tasks.findMany();
for (const task of tasks) {
  task.owner = await db.users.findUnique({ where: { id: task.ownerId } });
}

// 좋음: 조인/include를 쓴 단일 쿼리
const tasks = await db.tasks.findMany({
  include: { owner: true },
});
```

## 제한 없는 데이터 가져오기

```typescript
// 나쁨: 모든 레코드를 가져온다
const allTasks = await db.tasks.findMany();

// 좋음: 한도를 둔 페이지네이션
const tasks = await db.tasks.findMany({
  take: 20,
  skip: (page - 1) * 20,
  orderBy: { createdAt: 'desc' },
});
```

## 인덱스를 무시하는 쿼리

"인덱스를 추가하자"는 추측입니다. 측정은 쿼리 플랜입니다.

```sql
EXPLAIN ANALYZE
SELECT id, title FROM tasks
WHERE owner_id = 42 ORDER BY created_at DESC LIMIT 20;
```

출력에서 세 가지가 수정 방향을 정합니다.

| 보이는 것 | 의미 |
|---|---|
| 인덱스를 기대한 큰 테이블에서 `Seq Scan` | 이 조건에 쓸 수 있는 인덱스가 없다 |
| 추정 `rows=`가 실제와 한 자릿수 배수 이상 어긋남 | 통계가 오래되었다. 플래너가 잘못된 정보로 선택하고 있다 |
| 스캔 위에 `Sort` 노드 | 인덱스가 필터는 포괄하지만 `ORDER BY`는 포괄하지 않는다 |

열 하나가 아니라 **쿼리의 형태**에 맞춰 인덱스를 만듭니다. 복합 인덱스에서는 동등 조건 열이 먼저 오고, 그다음에 범위 또는 정렬 열이 옵니다.

```sql
CREATE INDEX idx_tasks_owner_created ON tasks (owner_id, created_at DESC);
```

**인덱스가 도움이 되지 않는 경우:**

| 상황 | 이유 |
|---|---|
| 선택도가 낮고 지배적인 값을 조회함 (95%가 `active`인 `status` 열에서 `active`로 필터) | 순차 스캔이 실제로 더 싸다. 플래너가 인덱스를 무시한다. 드문 값으로 필터하는 것은 반대의 경우이며, 부분 인덱스가 잘 처리한다 |
| 앞쪽 와일드카드 (`LIKE '%term'`) | 접두어가 없으면 B-tree가 탐색할 수 없다. 트라이그램이나 전문 검색이 필요하다 |
| 열에 함수 적용 (`WHERE lower(email) = ?`) | 일반 열 인덱스를 쓸 수 없다. 대신 표현식에 인덱스를 만든다 |
| 쓰기가 많은 테이블 | 인덱스마다 모든 `INSERT`/`UPDATE`에 세금이 붙는다. 읽기 이득만이 아니라 쓰기 비용도 측정한다 |

그 뒤에 `EXPLAIN ANALYZE`를 다시 실행합니다. 플랜을 바꾸지 못한 인덱스는 되돌립니다(4단계). 공짜가 아니기 때문입니다. 쓸 때마다 비용이 듭니다.

## 커넥션 풀 고갈

특징이 뚜렷합니다. **모든** 엔드포인트가 한꺼번에 느려지고, 느린 시간이 실행이 아니라 커넥션을 기다리는 데 쓰이며, 데이터베이스는 대부분 유휴 세션을 보고합니다.

```typescript
// 나쁨: 요청마다 또는 모듈마다 풀을 만든다 — 서버리스에서는 인스턴스 수만큼
// 곱해져서 데이터베이스의 커넥션 한도를 고갈시킨다
// 좋음: 프로세스당 풀 하나, 데이터베이스의 상한에 맞춰 크기를 정한다
const pool = new Pool({
  max: 10,                        // 인스턴스 수 × max가 max_connections 아래여야 한다
  idleTimeoutMillis: 30_000,
  connectionTimeoutMillis: 5_000, // 무한정 대기열에 쌓지 않고 빠르게 실패
});
```

**크다고 빠른 것은 아닙니다.** 데이터베이스가 동시에 실행할 수 있는 양보다 큰 풀은 대기열을 앱에서 데이터베이스로 옮길 뿐이고, 거기서는 더 보기 어렵습니다. 인스턴스 수에 상한이 없을 때(서버리스, 오토스케일링)의 해법은 더 높은 `max`가 아니라 커넥션을 멀티플렉싱하는 프록시(pgbouncer, RDS Proxy)입니다.

## 이미지 최적화 누락 (프런트엔드)

```html
<!-- 나쁨: 크기 지정 없음, 형식 최적화 없음 -->
<img src="/hero.jpg" />

<!-- 좋음: 히어로 / LCP 이미지 — 아트 디렉션 + 해상도 전환, 높은 우선순위 -->
<!--
  두 기법을 결합한다:
  - 아트 디렉션(media): 브레이크포인트마다 다른 크롭/구도
  - 해상도 전환(srcset + sizes): 화면 밀도에 맞는 파일 크기
-->
<picture>
  <!-- 모바일: 세로 크롭 (8:10) -->
  <source
    media="(max-width: 767px)"
    srcset="/hero-mobile-400.avif 400w, /hero-mobile-800.avif 800w"
    sizes="100vw"
    width="800"
    height="1000"
    type="image/avif"
  />
  <source
    media="(max-width: 767px)"
    srcset="/hero-mobile-400.webp 400w, /hero-mobile-800.webp 800w"
    sizes="100vw"
    width="800"
    height="1000"
    type="image/webp"
  />
  <!-- 데스크톱: 가로 크롭 (2:1) -->
  <source
    srcset="/hero-800.avif 800w, /hero-1200.avif 1200w, /hero-1600.avif 1600w"
    sizes="(max-width: 1200px) 100vw, 1200px"
    width="1200"
    height="600"
    type="image/avif"
  />
  <source
    srcset="/hero-800.webp 800w, /hero-1200.webp 1200w, /hero-1600.webp 1600w"
    sizes="(max-width: 1200px) 100vw, 1200px"
    width="1200"
    height="600"
    type="image/webp"
  />
  <img
    src="/hero-desktop.jpg"
    width="1200"
    height="600"
    fetchpriority="high"
    alt="Hero image description"
  />
</picture>

<!-- 좋음: 화면 아래쪽 이미지 — 지연 로딩 + 비동기 디코딩 -->
<img
  src="/content.webp"
  width="800"
  height="400"
  loading="lazy"
  decoding="async"
  alt="Content image description"
/>
```

## 불필요한 리렌더링 (React)

```tsx
// 나쁨: 렌더링마다 새 객체를 만들어 자식이 리렌더링된다
function TaskList() {
  return <TaskFilters options={{ sortBy: 'date', order: 'desc' }} />;
}

// 좋음: 안정적인 참조
const DEFAULT_OPTIONS = { sortBy: 'date', order: 'desc' } as const;
function TaskList() {
  return <TaskFilters options={DEFAULT_OPTIONS} />;
}

// 비싼 컴포넌트에는 React.memo를 쓴다
const TaskItem = React.memo(function TaskItem({ task }: Props) {
  return <div>{/* 비싼 렌더링 */}</div>;
});

// 비싼 계산에는 useMemo를 쓴다
function TaskStats({ tasks }: Props) {
  const stats = useMemo(() => calculateStats(tasks), [tasks]);
  return <div>{stats.completed} / {stats.total}</div>;
}
```

## 큰 번들 크기

```typescript
// 최신 번들러(Vite, webpack 5+)는 의존성이 ESM을 제공하고 package.json에
// `sideEffects: false`가 표시되어 있다면 named import의 트리 셰이킹을 알아서 처리한다.
// import 스타일을 바꾸기 전에 프로파일링한다 — 실제 이득은 분할과 지연 로딩에서 나온다.

// 좋음: 무겁고 드물게 쓰는 기능은 동적 import
const ChartLibrary = lazy(() => import('./ChartLibrary'));

// 좋음: Suspense로 감싼 라우트 수준 코드 분할
const SettingsPage = lazy(() => import('./pages/Settings'));

function App() {
  return (
    <Suspense fallback={<Spinner />}>
      <SettingsPage />
    </Suspense>
  );
}
```

## 캐싱 누락 (백엔드)

만들기 비싸고, 바뀌는 것보다 훨씬 자주 읽는 것을 캐시합니다. 이미 빠른 쿼리를 캐시하면 얻는 것 없이 네트워크 홉, 오래됨(staleness) 버그, 유지해야 할 축출 정책만 생깁니다.

**계층을 의도적으로 고릅니다:**

| 계층 | 보이는 범위 | 사용할 때 | 비용 |
|---|---|---|---|
| 프로세스 내부 (`Map`, LRU) | 인스턴스 하나 | 작고 자주 쓰이며 인스턴스별 오래됨을 허용할 수 있을 때 | 인스턴스마다 따로 어긋난다. 무효화가 하나에만 닿는다 |
| 공유 (Redis, Memcached) | 모든 인스턴스 | 인스턴스끼리 값이 일치해야 하거나, 값을 다시 계산하기 비쌀 때 | 네트워크 홉, 그리고 운영하고 모니터링할 서비스가 하나 더 생김 |
| CDN / 엣지 | URL별로 모두에게 | 응답이 공개이고 같은 키에 동일할 때 | 무효화가 어렵다. 잘못된 응답을 빠르게 회수할 수 없다고 가정한다 |

```typescript
// 자주 읽고 거의 바뀌지 않는 데이터를 캐시한다
const CACHE_TTL = 5 * 60 * 1000; // 5분
let cachedConfig: AppConfig | null = null;
let cacheExpiry = 0;

async function getAppConfig(): Promise<AppConfig> {
  if (cachedConfig && Date.now() < cacheExpiry) {
    return cachedConfig;
  }
  cachedConfig = await db.config.findFirst();
  cacheExpiry = Date.now() + CACHE_TTL;
  return cachedConfig;
}

// 정적 자산용 HTTP 캐싱 헤더
app.use('/static', express.static('public', {
  maxAge: '1y',           // 1년간 캐시
  immutable: true,        // 재검증하지 않음 (파일 이름에 콘텐츠 해싱 사용)
}));

// API 응답용 Cache-Control
res.set('Cache-Control', 'public, max-age=300'); // 5분
```

**키 설계가 정확성을 좌우합니다.** 응답을 바꾸는 모든 입력이 키에 들어가야 합니다: 테넌트, 로케일, 권한, 기능 플래그. 조회자가 빠진 키는 한 사용자의 데이터가 다른 사용자에게 제공되는 경로이고, 그것이 성능 개선이라는 이름으로 출시됩니다.

**무효화 전략은 셋이 아니라 하나만 고릅니다:**

| 전략 | 트레이드오프 |
|---|---|
| TTL | 가장 단순하다. TTL까지의 오래됨을 받아들이는 것이므로 허용 구간을 명시한다 |
| 이벤트 또는 태그 기반 | 쓰기 시점에 최신이지만, 쓰는 쪽이 캐시 토폴로지를 알아야 한다 |
| 버전 키 (`user:42:profile:v7`) | 무효화하지 않고 옛 키를 읽지 않을 뿐이다. 축출될 때까지 메모리를 쓴다 |

**스탬피드를 막습니다.** 인기 키가 만료되면 모든 동시 요청이 함께 미스를 내고 원본이 한꺼번에 전체 부하를 떠안습니다. 이래서 캐시가 장애를 막지 못하고 장애로 바뀝니다. 요청 하나가 다시 계산하는 동안 오래된 값을 제공하거나(`stale-while-revalidate`), 동시 미스를 진행 중인 하나의 프라미스 뒤로 병합해 N명의 대기자가 재계산 한 번만 일으키게 합니다.

**캐시하지 않을 것:** 오래됨이 곧 정확성 버그가 되는 모든 것(잔액, 권한, 결제 시점의 재고), 그리고 사용자를 식별하지 않는 키 아래의 사용자별 데이터. 요청 병합, 쓰기 전략, 네거티브 캐싱, 캐시 체크리스트는 `../references/shared/performance-checklist.md#caching-strategies`를 봅니다.
