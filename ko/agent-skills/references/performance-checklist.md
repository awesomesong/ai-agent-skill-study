# 성능 체크리스트

웹 애플리케이션 성능을 위한 빠른 참조 체크리스트입니다. `performance-optimization` 스킬과 함께 사용하세요.

## 목차

- [Core Web Vitals 목표](#core-web-vitals-targets)
- [TTFB 진단](#ttfb-diagnosis)
- [프론트엔드 체크리스트](#frontend-checklist)
- [백엔드 체크리스트](#backend-checklist)
- [캐싱 전략](#caching-strategies)
- [측정 명령](#measurement-commands)
- [흔한 안티패턴](#common-anti-patterns)

## Core Web Vitals 목표

| 지표 | 좋음 | 개선 필요 | 나쁨 |
|--------|------|------------|------|
| LCP (Largest Contentful Paint) | ≤ 2.5s | ≤ 4.0s | > 4.0s |
| INP (Interaction to Next Paint) | ≤ 200ms | ≤ 500ms | > 500ms |
| CLS (Cumulative Layout Shift) | ≤ 0.1 | ≤ 0.25 | > 0.25 |

## TTFB 진단

TTFB가 느릴 때(> 800ms)는 DevTools Network 워터폴에서 각 구성 요소를 확인합니다.

- [ ] **DNS 조회**가 느리다 → 알려진 오리진에 `<link rel="dns-prefetch">` 또는 `<link rel="preconnect">`를 추가한다
- [ ] **TCP/TLS 핸드셰이크**가 느리다 → HTTP/2를 켜고, 엣지 배포를 고려하고, keep-alive를 확인한다
- [ ] **서버 처리**가 느리다 → 백엔드를 프로파일링하고, 느린 쿼리를 확인하고, 캐싱을 추가한다

## 프론트엔드 체크리스트

### 이미지
- [ ] 이미지가 최신 포맷(WebP, AVIF)을 쓴다
- [ ] 이미지가 반응형 크기를 갖는다 (`srcset`과 `sizes`)
- [ ] 이미지와 `<source>` 요소에 명시적인 `width`와 `height`가 있다 (아트 디렉션에서 CLS 방지)
- [ ] 폴드 아래 이미지는 `loading="lazy"`와 `decoding="async"`를 쓴다
- [ ] 히어로/LCP 이미지는 `fetchpriority="high"`를 쓰고 지연 로딩하지 않는다

### JavaScript
- [ ] 번들 크기가 gzip 기준 200KB 미만이다 (초기 로드)
- [ ] 라우트와 무거운 기능에 동적 `import()`로 코드 분할을 한다
- [ ] 트리 셰이킹이 켜져 있다 (의존성이 ESM을 제공하고 `sideEffects: false`를 표시하는지 확인)
- [ ] `<head>`에 블로킹 JavaScript가 없다 (`defer` 또는 `async` 사용)
- [ ] 무거운 연산은 Web Worker로 넘긴다 (해당하는 경우)
- [ ] 같은 props로 다시 렌더링되는 비싼 컴포넌트에 `React.memo()`를 쓴다
- [ ] `useMemo()` / `useCallback()`은 프로파일링에서 이점이 확인된 곳에만 쓴다
- [ ] 긴 작업(> 50ms)을 쪼개 메인 스레드를 비워 둔다 — INP의 핵심 수단
- [ ] 오래 걸리는 반복문 안에서 `yieldToMain` 패턴을 써서 청크 사이에 입력 이벤트가 실행되게 한다
- [ ] 가능한 곳에서는 최신 스케줄링 API를 쓴다. `scheduler.yield()`(권장), 우선순위가 있는 `scheduler.postTask()`, 필요할 때만 양보하는 `isInputPending()`
- [ ] 미뤄도 되는 급하지 않은 작업(분석 데이터 전송, 프리페치, 워밍업)에는 `requestIdleCallback`을 쓴다
- [ ] 중요하지 않은 작업(예: 분석, 로깅)은 이벤트 핸들러 밖으로 미뤄서 상호작용에 대한 응답이 지연되지 않게 한다
- [ ] 서드파티 스크립트는 `async` / `defer`로 로드하고, 크기를 감사하며, 무거운 것(채팅 위젯, 임베드)은 파사드(facade) 뒤에 둔다

### CSS
- [ ] 크리티컬 CSS를 인라인하거나 프리로드한다
- [ ] 중요하지 않은 스타일에 렌더링을 막는 CSS가 없다
- [ ] 프로덕션에서 CSS-in-JS 런타임 비용이 없다 (추출 방식 사용)

### 폰트
- [ ] 폰트 패밀리는 2~3개, 패밀리당 굵기는 2~3개로 제한한다 (굵기가 하나 늘 때마다 요청이 하나 늘어난다)
- [ ] WOFF2 포맷만 쓴다 (가장 작고 범용 지원 — WOFF/TTF/EOT는 건너뛴다)
- [ ] 가능하면 자체 호스팅한다 (서드파티 폰트 CDN은 DNS + TCP + TLS 왕복을 추가한다)
- [ ] LCP에 중요한 폰트는 프리로드한다: `<link rel="preload" as="font" type="font/woff2" crossorigin>`
- [ ] `font-display: swap`(중요하지 않으면 `optional`)으로 FOIT가 렌더링을 막지 않게 한다
- [ ] `unicode-range`로 서브셋을 만들어 각 페이지에 필요한 글리프만 보낸다
- [ ] 여러 굵기/스타일이 필요하면 가변 폰트를 고려한다 (파일 하나가 여러 개를 대체한다)
- [ ] 폰트 교체 시 CLS를 줄이도록 `size-adjust`, `ascent-override`, `descent-override`로 대체 폰트의 메트릭을 조정한다
- [ ] 커스텀 폰트를 쓰기 전에 시스템 폰트 스택을 먼저 고려한다

### 네트워크
- [ ] 정적 자산은 긴 `max-age` + 콘텐츠 해싱으로 캐시한다
- [ ] 적절한 곳에서 API 응답을 캐시한다 (`Cache-Control`)
- [ ] HTTP/2 또는 HTTP/3이 켜져 있다
- [ ] 알려진 오리진에 대해 리소스를 미리 연결한다 (`<link rel="preconnect">`)
- [ ] `fetchpriority`를 `<img>`뿐 아니라 중요한 비이미지 리소스(예: 핵심 `<link rel="preload">`, 폴드 위 `<script>`)에도 쓴다
- [ ] 불필요한 리디렉션이 없다

### 렌더링
- [ ] 레이아웃 스래싱(강제 동기 레이아웃)이 없다
- [ ] 애니메이션은 `transform`과 `opacity`를 쓴다 (GPU 가속)
- [ ] 긴 목록은 가상화한다 (예: `react-window`)
- [ ] 불필요한 전체 페이지 리렌더링이 없다
- [ ] 화면 밖 영역에는 `contain-intrinsic-size`와 함께 `content-visibility: auto`를 써서 보이지 않는 영역의 레이아웃/페인트를 건너뛴다
- [ ] `unload` 이벤트 핸들러가 없고 HTML 응답에 `Cache-Control: no-store`가 없다 — 뒤로/앞으로 캐시(bfcache) 적격성을 유지한다

## 백엔드 체크리스트

### 데이터베이스
- [ ] N+1 쿼리 패턴이 없다 (즉시 로딩 / 조인 사용)
- [ ] 쿼리에 적절한 인덱스가 있다
- [ ] 목록 엔드포인트에 페이지네이션이 있다 (`SELECT * FROM table`은 절대 금지)
- [ ] 커넥션 풀링이 설정되어 있다
- [ ] 느린 쿼리 로깅이 켜져 있다

#### 쿼리 플랜
- [ ] `EXPLAIN ANALYZE`를 수정 후뿐 아니라 수정 **전에도** 캡처한다 — 이것이 기준선이다
- [ ] 큰 테이블의 `Seq Scan`을 이해한다. 인덱스가 없거나, 쓸 수 없거나, 실제로 쓸 가치가 없는 경우다
- [ ] 추정 `rows=`와 실제 `rows=`의 차이가 한 자릿수 배수 이내다 (그렇지 않으면 인덱스를 건드리기 전에 통계를 갱신한다)
- [ ] 복합 인덱스가 흡수할 수 있는 `Sort` 노드가 없다
- [ ] 변경 후 플랜을 다시 확인한다 — 플랜을 바꾸지 못한 인덱스는 되돌린다

#### 인덱스 전략
- [ ] 복합 인덱스의 컬럼 순서는 동등 조건이 먼저, 그다음 범위/정렬이다
- [ ] 인덱스가 컬럼 하나만 따로 보지 않고 쿼리 형태(필터 + 정렬)를 포괄한다
- [ ] 자주 읽는 경로에는 커버링 인덱스를 고려한다 (인덱스 전용 스캔은 힙 조회를 피한다)
- [ ] 선택도가 낮은 컬럼은 *지배적인 값*에 대해서는 인덱싱하지 않는다. 부분 인덱스는 드문 값 쿼리(`WHERE status = 'failed'`)에는 여전히 쓸모가 있다
- [ ] 쿼리가 함수를 적용하는 곳에는 표현식 인덱스를 쓴다 (`lower(email)`)
- [ ] 앞쪽 와일드카드 검색에는 B-tree가 아니라 전문 검색 또는 트라이그램 인덱스를 쓴다
- [ ] 쓰기가 많은 테이블에서는 쓰기 비용을 측정한다 (인덱스마다 모든 `INSERT`/`UPDATE`에 세금이 붙는다)
- [ ] 쓰지 않거나 중복된 인덱스는 삭제한다 (쓰기 비용만 들고 얻는 것이 없다)

#### 커넥션 풀링
- [ ] 요청당이나 모듈당이 아니라 프로세스당 풀 하나를 쓴다
- [ ] `인스턴스 수 × 풀 최대치`가 데이터베이스의 `max_connections` 아래에 머문다
- [ ] `connectionTimeoutMillis`를 설정해 고갈 시 무한정 대기하지 않고 빠르게 실패하게 한다
- [ ] 크기를 바꾸기 전에 고갈 원인을 진단한다. 커넥션을 잡고 있는 것(긴 트랜잭션, 빠뜨린 `await`, 누수된 클라이언트)을 찾는다
- [ ] 서버리스 / 오토스케일링 환경은 풀을 키우는 대신 멀티플렉싱 프록시(pgbouncer, RDS Proxy)를 앞에 둔다

### API
- [ ] 응답 시간이 200ms 미만이다 (p95)
- [ ] 요청 핸들러에 동기식 무거운 연산이 없다
- [ ] 개별 호출을 반복하지 않고 대량 연산을 쓴다
- [ ] 응답 압축 (gzip/brotli)
- [ ] 적절한 캐싱 (인메모리, Redis, CDN)

### 인프라
- [ ] 정적 자산에 CDN을 쓴다
- [ ] 서버가 사용자와 가까운 곳에 있다 (또는 엣지 배포)
- [ ] 수평 확장이 설정되어 있다 (필요한 경우)
- [ ] 로드 밸런서용 헬스 체크 엔드포인트가 있다

## 캐싱 전략

판단 근거(어느 계층에 둘지, 어떤 무효화 전략을 쓸지, 무엇을 절대 캐시하지 않을지)는 `performance-optimization` 스킬에 있습니다. 이 절은 읽기/쓰기 패턴과 체크리스트를 다룹니다.

### 읽기와 쓰기 패턴

| 패턴 | 동작 방식 | 쓰는 때 | 주의할 점 |
|---|---|---|---|
| **Cache-aside** (지연 로딩) | 앱이 캐시를 확인하고, 미스가 나면 오리진에서 읽어 캐시를 채운다 | 기본 선택. 읽기가 많고 처음 한 번의 콜드 히트를 감수할 수 있을 때 | 미스마다 오리진을 치므로 스탬피드 방어가 필요하다 |
| **Read-through** | 미스가 나면 캐시 계층이 직접 로드한다 | 로드 경로를 모든 호출 지점이 아니라 한 곳에 두고 싶을 때 | 오리진 지연이 가려진다. 느린 오리진이 느린 캐시처럼 보인다 |
| **Write-through** | 쓰기가 캐시와 오리진에 동기적으로 함께 간다 | 쓰기 후 읽기에서 오래된 값을 절대 보면 안 될 때 | 모든 쓰기에 캐시 지연이 더해진다 |
| **Write-behind** (write-back) | 쓰기는 캐시에 반영되고 오리진은 비동기로 갱신된다 | 쓰기가 많고 오리진이 병목일 때 | 플러시 전에 캐시가 죽으면 데이터 손실 구간이 생긴다. 설명할 수 있는 내구성이 필요하다 |

### 네거티브 캐싱

결과의 *부재*도 캐시합니다. 조회할 때마다 미스가 나는 키(반복문에서 계속 찔러 보는 존재하지 않는 사용자 ID, 404 에셋)는 모든 요청을 오리진으로 보냅니다. 이는 정상 경로만 보호하는 캐시입니다.

- 명시적인 "찾을 수 없음" 표지 값을 저장하되, 긍정 항목보다 **짧은** TTL을 쓴다
- 새로 만든 레코드가 곧바로 나타나도록 네거티브 TTL을 충분히 짧게 유지한다
- 오리진의 *오류*를 네거티브 캐시 항목으로 만들지 않는다. 그러면 실패한 1분이 여러 분으로 늘어난다

### 요청 병합(스탬피드 방어)

재계산은 한 번, 대기자는 N명. 핫 키가 만료될 때 동시 부하 전체가 오리진으로 전달되는 것을 막습니다.

```typescript
const inFlight = new Map<string, Promise<unknown>>();

function loadOnce<T>(key: string, fetcher: () => Promise<T>): Promise<T> {
  const existing = inFlight.get(key) as Promise<T> | undefined;
  if (existing) return existing;
  const p = fetcher().finally(() => inFlight.delete(key));
  inFlight.set(key, p);
  return p;
}
```

공유 캐시에서는 같은 아이디어를 쓰려면 분산 락이 필요하거나, 대기자가 막히는 대신 오래된 값을 제공하도록 `stale-while-revalidate`를 써야 합니다.

### 캐시 체크리스트
- [ ] 캐시할 호출이 비싸다는 것을 먼저 측정했다 (빠른 호출을 캐시하면 홉만 하나 늘고 얻는 것이 없다)
- [ ] 읽기/쓰기 비율이 캐시를 정당화한다 (쓰기보다 훨씬 자주 다시 읽는다)
- [ ] 캐시 키에 응답이 달라지는 모든 입력이 들어 있다. 테넌트, 보는 사람, 로케일, 권한, 기능 플래그
- [ ] 사용자를 식별하지 않는 키로 사용자별 데이터를 캐시하지 않는다
- [ ] 무효화 전략을 하나만 고른다 (TTL, 이벤트/태그, 버전 키 중에서). 우연히 섞이게 두지 않는다
- [ ] 허용 가능한 오래됨(staleness)의 범위를 입력한 TTL이 암시하게 두지 않고 문서로 적어 둔다
- [ ] 핫 키에 스탬피드 방어가 있다 (병합, 락, 또는 `stale-while-revalidate`)
- [ ] 부정 결과는 더 짧은 TTL로 캐시하고, 오리진 오류는 절대 캐시하지 않는다
- [ ] 축출 정책과 메모리 상한을 설정한다 (무제한 캐시는 메모리 누수다)
- [ ] 적중률을 모니터링한다 — 아무도 측정하지 않는 캐시는 가정일 뿐이고, 낮은 적중률은 순전히 오버헤드다
- [ ] 오래된 값이 정합성 버그가 되는 것(잔액, 권한, 결제 시점의 재고)은 캐시하지 않는다

## 측정 명령

### INP 필드 데이터와 DevTools 작업 흐름

1. **필드 데이터를 먼저** — 최적화하기 전에 [CrUX Vis](https://developer.chrome.com/docs/crux/vis)나 RUM 도구에서 실제 사용자의 INP를 확인한다
2. **느린 상호작용 찾기** — DevTools → Performance 패널을 열고 상호작용하며 녹화한다. 클릭/키 입력으로 발생한 긴 작업을 찾는다
3. **중급 Android에서 테스트** — INP 문제는 느린 하드웨어에서만 드러나는 경우가 많다. 실제 기기나 DevTools CPU 스로틀링(4×–6× 느리게)을 쓴다

```bash
# Lighthouse CLI
npx lighthouse http://localhost:3000 --output json --output-path ./report.json

# 번들 분석
npx webpack-bundle-analyzer stats.json
# Vite의 경우:
npx vite-bundle-visualizer

# 번들 크기 확인
npx bundlesize
```

```javascript
// 코드에서 Web Vitals 측정
import { onLCP, onINP, onCLS } from 'web-vitals';
onLCP(console.log);
onINP(console.log);
onCLS(console.log);

// 상호작용 수준 세부 정보가 있는 INP (attribution 빌드). attribution 빌드는
// 같은 이름을 내보내므로, 두 빌드를 한 모듈에서 함께 쓰면 별칭을 붙인다.
import { onINP as onINPWithAttribution } from 'web-vitals/attribution';
onINPWithAttribution(({ value, attribution }) => {
  const { interactionTarget, inputDelay, processingDuration, presentationDelay } = attribution;
  console.log({ value, interactionTarget, inputDelay, processingDuration, presentationDelay });
});
```

## 흔한 안티패턴

| 안티패턴 | 영향 | 해결 |
|---|---|---|
| N+1 쿼리 | DB 부하가 선형으로 증가 | 조인, include, 일괄 로딩 사용 |
| 제한 없는 쿼리 | 메모리 고갈, 타임아웃 | 항상 페이지네이션하고 LIMIT 추가 |
| 인덱스 누락 | 데이터가 늘수록 읽기가 느려짐 | 필터/정렬 컬럼에 인덱스 추가 |
| 플랜을 읽지 않고 인덱싱 | 쓰기 비용은 내는데 읽기 이득은 증명되지 않음 | 전후로 `EXPLAIN ANALYZE`. 플랜이 같으면 되돌림 |
| 중복 / 미사용 인덱스 | 모든 쓰기가 비용을 치름 | 사용 통계를 감사하고 아무도 읽지 않는 것은 삭제 |
| 요청마다 커넥션 풀 생성 | 부하 시 `max_connections` 고갈 | 프로세스당 풀 하나. 서버리스는 프록시 사용 |
| 보는 사람이 빠진 캐시 키 | 한 사용자의 데이터가 다른 사용자에게 제공됨 | 테넌트, 보는 사람, 로케일, 권한으로 키 구성 |
| 무제한 캐시 | 최적화의 탈을 쓴 메모리 누수 | 축출 정책과 메모리 상한 설정 |
| 핫 키의 캐시 스탬피드 | 만료 시 오리진이 동시 부하 전체를 받음 | 미스를 병합하거나 `stale-while-revalidate` 사용 |
| 레이아웃 스래싱 | 끊김, 프레임 드롭 | DOM 읽기를 모아서 처리한 뒤 쓰기를 모아서 처리 |
| 최적화되지 않은 이미지 | 느린 LCP, 낭비되는 대역폭 | WebP, 반응형 크기, 지연 로딩 사용 |
| 큰 번들 | 느린 Time to Interactive | 코드 분할, 트리 셰이킹, 의존성 감사 |
| 메인 스레드 차단 | 나쁜 INP, 응답 없는 UI | `scheduler.yield()` / `yieldToMain`으로 긴 작업을 쪼개고 Web Worker로 넘김 |
| 메모리 누수 | 메모리 증가, 결국 크래시 | 리스너, 인터벌, ref 정리 |
