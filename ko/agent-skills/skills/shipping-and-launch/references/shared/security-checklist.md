# 보안 체크리스트

웹 애플리케이션 보안을 빠르게 훑어보는 레퍼런스입니다. `security-and-hardening` 스킬과 함께 사용하세요.

## 목차

- [위협 모델링 (여기서 시작)](#threat-modeling-start-here)
- [커밋 전 점검](#pre-commit-checks)
- [인증](#authentication)
- [인가](#authorization)
- [입력 검증](#input-validation)
- [보안 헤더](#security-headers)
- [CORS 설정](#cors-configuration)
- [데이터 보호](#data-protection)
- [의존성 보안](#dependency-security)
- [AI / LLM 보안](#ai--llm-security)
- [오류 처리](#error-handling)
- [OWASP Top 10 빠른 참조](#owasp-top-10-quick-reference)
- [LLM용 OWASP Top 10 빠른 참조](#owasp-top-10-for-llms-quick-reference)

## 위협 모델링 (여기서 시작)

통제 수단을 찾기 전에 5분 동안 공격자처럼 생각해 보세요.

- [ ] 신뢰 경계를 그렸다 (요청, 업로드, 웹훅, 서드파티 API, LLM 출력, 내가 통제하지 않는 프로세스가 쓴 로컬 값)
- [ ] 자산을 정했다 (자격 증명, 개인 식별 정보(PII), 결제 데이터, 관리자 작업, 자금 이동)
- [ ] 경계마다 STRIDE를 돌렸다 (Spoofing 위장, Tampering 변조, Repudiation 부인, Info disclosure 정보 노출, DoS 서비스 거부, Elevation 권한 상승)
- [ ] 사용 사례 옆에 오남용 사례를 적었다 ("이걸 어떻게 악용할 수 있을까?")

## 커밋 전 점검

- [ ] 코드에 비밀 값이 없다 (`git diff --cached -i -G'password|secret|api_key|token' --name-only` — 스테이징된 diff가 일치하는 파일의 이름만 나열하고 값 자체는 절대 출력하지 않습니다. 출력이 있으면 커밋 전에 해당 파일을 검토하세요)
- [ ] `.gitignore`가 `.env`, `.env.local`, `*.pem`, `*.key`를 포함한다
- [ ] `.env.example`에는 실제 비밀 값이 아닌 자리표시자 값을 쓴다

## 인증

- [ ] 비밀번호를 bcrypt(라운드 12 이상), scrypt, argon2로 해시한다
- [ ] 세션 쿠키: `httpOnly`, `secure`, `sameSite: 'lax'`
- [ ] 세션 만료를 설정했다 (합리적인 max-age)
- [ ] 로그인 엔드포인트에 속도 제한을 둔다 (15분당 10회 이하)
- [ ] 비밀번호 재설정 토큰: 시간 제한(1시간 이하), 1회용
- [ ] 반복 실패 시 계정을 잠근다 (선택, 알림과 함께)
- [ ] 민감한 작업에 MFA를 지원한다 (선택이지만 권장)

## 인가

- [ ] 보호된 모든 엔드포인트가 인증을 확인한다
- [ ] 모든 리소스 접근이 소유권/역할을 확인한다 (IDOR 방지)
- [ ] 관리자 엔드포인트는 관리자 역할 검증을 요구한다
- [ ] API 키는 필요한 최소 권한으로 범위를 제한한다
- [ ] JWT 토큰을 검증한다 (서명, 만료, 발급자)

## 입력 검증

- [ ] 모든 사용자 입력을 시스템 경계(API 라우트, 폼 핸들러)에서 검증한다
- [ ] 검증에 거부 목록이 아니라 허용 목록을 쓴다
- [ ] 문자열 길이를 제한한다 (최소/최대)
- [ ] 숫자 범위를 검증한다
- [ ] 이메일, URL, 날짜 형식을 적절한 라이브러리로 검증한다
- [ ] 파일 업로드: 유형 제한, 크기 제한, 내용 검증
- [ ] SQL 쿼리를 매개변수화한다 (문자열 연결 금지)
- [ ] HTML 출력을 인코딩한다 (프레임워크의 자동 이스케이프 사용)
- [ ] 리다이렉트 전에 URL을 검증한다 (오픈 리다이렉트 방지)
- [ ] 서버 측 URL 가져오기는 허용 목록으로 제한하고, 사설/예약 IP를 차단한다 (SSRF 방지)
- [ ] 파괴적인 경로 작업(삭제/이동/덮어쓰기): 심볼릭 링크를 해석하고, 허용된 루트를 두고, 최소 깊이를 지키고, 호출 전에 소유권 증거를 읽는다

### 파괴적인 경로 작업

데이터가 지정한 대상을 가두는 방법입니다. 먼저 해석(resolve)한 다음 판단하고, 그 결과는 승인이 아니라 후보로 취급하세요.

```typescript
import { realpath, readFile } from 'node:fs/promises';
import { resolve, relative, isAbsolute, join, sep } from 'node:path';

const ALLOWED_ROOTS = ['/var/lib/myapp/sessions']; // 패턴이 아니라 허용 목록
const MIN_DEPTH = 1;                               // 루트 자체가 대상이 되지 않도록

async function resolveDeletable(candidate: string, expectedOwner: string) {
  const target = await realpath(resolve(candidate)); // 검사 전에 심볼릭 링크를 해석한다
  const inRoot = ALLOWED_ROOTS.some((root) => {
    const rel = relative(root, target);
    // `rel === '..'` / `'../'`만 거른다. 단순한 `startsWith('..')`는
    // `..cache`라는 이름의 정당한 하위 항목까지 거부해 버린다.
    if (rel === '' || rel === '..' || rel.startsWith(`..${sep}`) || isAbsolute(rel)) return false;
    return rel.split(sep).length >= MIN_DEPTH;
  });
  if (!inRoot) throw new Error(`refusing: outside allowed roots (${target})`);

  const owner = await readFile(join(target, '.owner'), 'utf8').catch(() => null);
  if (owner?.trim() !== expectedOwner) throw new Error(`refusing: unproven owner (${target})`);
  return target;
}
```

이 코드가 하지 못하는 일이 있으며, 스니펫을 복사하는 곳마다 이 점을 밝혀야 합니다.

- **마커는 자기 증명입니다.** 루트 안에 쓸 수 있는 것이면 무엇이든 `.owner`를 쓸 수 있습니다. `expectedOwner`는 인증된 상태에서 가져와야 하며, 마커는 무결성 보호(제한적인 소유권 또는 MAC)가 있어야 비로소 잘못 도출된 대상에 대한 일관성 검사가 아니라 승인이 됩니다.
- **경로를 반환하면 검사/사용 사이에 경쟁 상태가 남습니다.** 신뢰할 수 없는 프로세스가 검사와 호출 사이에 상위 경로를 바꿔치기할 수 있다면, no-follow와 루트 하위 제한 의미론을 가진 디스크립터로 작업하거나, 그 시간 동안 계층 구조가 변하지 않음을 보장하세요.

## 보안 헤더

```
Content-Security-Policy: default-src 'self'; script-src 'self'
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
X-XSS-Protection: 0  (비활성화, CSP에 의존)
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
```

## CORS 설정

```typescript
// 제한적 설정 (권장)
cors({
  origin: ['https://yourdomain.com', 'https://app.yourdomain.com'],
  credentials: true,
  methods: ['GET', 'POST', 'PUT', 'PATCH', 'DELETE'],
  allowedHeaders: ['Content-Type', 'Authorization'],
})

// 프로덕션에서는 절대 쓰지 말 것:
cors({ origin: '*' })  // 모든 출처를 허용한다
```

## 데이터 보호

- [ ] 민감한 필드를 API 응답에서 제외한다 (`passwordHash`, `resetToken` 등)
- [ ] 민감한 데이터를 로그에 남기지 않는다 (비밀번호, 토큰, 전체 카드 번호)
- [ ] 규제가 요구하면 PII를 저장 시 암호화한다
- [ ] 모든 외부 통신에 HTTPS를 쓴다
- [ ] 데이터베이스 백업을 암호화한다
- [ ] 개인 데이터를 분류하고, 명시한 목적에 맞춰 수집하며, 최소화한다
- [ ] 개인 데이터에 보관 기한과 실제로 동작하는 삭제 경로가 있다 (백업, 캐시, 인덱스 포함)
- [ ] 필요한 곳에서는 내보내기/삭제(정보 주체) 요청을 지원하며, 서드파티 공유에는 동의와 데이터 처리 계약이 있다

## 의존성 보안

먼저 **설치 경계**를 찾습니다. 패키지가 상위 `workspaces` 선언과 일치하면 그 워크스페이스 루트를 쓰고, 아니면 매니페스트와 의존성 그래프를 모두 가진 가장 가까운 프로젝트 루트를 씁니다. 그 경계에서 `packageManager`(있는 경우), 락파일, CI 명령이 서로 일치하는지 확인합니다. 서로 어긋나거나 경쟁하는 매니저의 락파일이 함께 있으면 멈추세요. 중첩된 프로젝트가 독립적인 것은 상위 워크스페이스 밖에 있을 때뿐이며, 독립된 하위 프로젝트는 다른 매니저를 써도 괜찮습니다.

| 매니저/버전 신호 | 고정/불변 CI 설치 | 알려진 권고 감사 |
|---|---|---|
| npm (`package-lock.json` 또는 `npm-shrinkwrap.json`) | `npm ci` | `npm audit` |
| pnpm | `pnpm install --frozen-lockfile` | `pnpm audit` |
| Yarn 2+ | `yarn install --immutable` | `yarn npm audit -A -R` |
| Yarn 1 | `yarn install --frozen-lockfile` | `yarn audit` |

표에 없는 매니저나 버전은 공식 문서를 확인하세요. 다른 매니저의 명령이나 더 새로운 기본값으로 대체하지 마세요.

### 설치 스크립트 관문

기본값을 검증하지 않은 클라이언트에서 일반 설치부터 실행해 의존성 라이프사이클 스크립트를 알아내려 하지 마세요.

1. 의존성 스크립트를 끈 상태로, 또는 문서화된 기본 거부 정책과 실패 시 차단(fail-closed) 강제 수단을 갖춘 상태로 부트스트랩합니다.
2. 승인하기 전에 정확한 스크립트 소스와 패키지 버전을 살펴봅니다.
3. 설치 경계에 가장 좁은 네이티브 허용/거부 정책을 기록하고 커밋합니다.
4. 그 정책으로 깨끗한 고정/불변 설치를 실행하고, 필요한 패키지가 여전히 빌드되는지 확인합니다.

**특정 시점의 스냅샷:** 패키지 매니저의 기본값과 명령 이름은 빠르게 바뀝니다. 이 표에 의존하기 전에 고정한 클라이언트의 최신 공식 문서로 검증하세요.

| 매니저 버전 | 네이티브 정책 |
|---|---|
| 세분화된 승인을 검증하지 못한 npm | `npm ci --ignore-scripts`로 부트스트랩하거나, 프로젝트 전체 차단이 목적이면 `ignore-scripts=true`를 영구 설정합니다. 검토를 마친 의존성 스크립트를 허용하기 전까지는 스크립트를 꺼 두거나 의도적으로 업그레이드하세요. |
| npm 11.18.x (11.18.0에서 검증) | 검토하지 않은 의존성 스크립트가 기본적으로 경고와 함께 실행됩니다. 일반 설치 전에 `strict-allow-scripts=true`를 강제한 다음, 설치 경계에서 워크스페이스를 인식하지 않는 `npm install-scripts ls`를 사용합니다. 승인은 버전을 고정하고 거부는 이름 전체에 적용하세요. |
| npm 12.x (12.0.1에서 검증) | 검토하지 않은 의존성 스크립트는 기본적으로 건너뜁니다. `strict-allow-scripts=true`이면 스크립트가 있는 것만으로 실행 전에 설치가 실패합니다. 같은 `npm install-scripts` 검토 및 승인 흐름을 씁니다. |
| pnpm 11+ | `pnpm approve-builds`를 쓰고 `allowBuilds` 결정을 커밋합니다. `strictDepBuilds`의 기본값이 `true`라서 검토하지 않은 빌드는 실패합니다. |
| pnpm 10.26–10.x | `allowBuilds`를 명시적으로 설정하거나, 기존 `onlyBuiltDependencies` / `ignoredBuiltDependencies` 목록과 함께 `pnpm approve-builds`를 씁니다. `strictDepBuilds: true`로 설정하세요. v10의 기본값은 `false`입니다. |
| pnpm 10.1–10.25 | `pnpm approve-builds`가 기존 목록을 기록합니다. 지원되는 곳(10.3+)에서는 `strictDepBuilds`를 켭니다. |
| 더 오래되었거나 알 수 없는 pnpm | `pnpm install --frozen-lockfile --ignore-scripts`로 부트스트랩합니다. 고정한 버전이 강제 가능한 정책을 문서화하지 않았다면 스크립트를 꺼 두세요. |
| Yarn 4.14+ | 의존성 postinstall이 기본적으로 비활성화되어 있습니다. 필요한 예외만 최상위 `dependenciesMeta.<package>.built: true`로 허용하세요. |
| Yarn 2–4.13 | `.yarnrc.yml`에 `enableScripts: false`를 설정한 다음, 필요한 예외만 최상위 `dependenciesMeta.<package>.built: true`로 허용합니다. 스크립트를 전역으로 켜지 마세요. |
| Yarn 1 | `yarn install --ignore-scripts`로 부트스트랩합니다. 고정한 클라이언트가 문서화한 워크플로에서 필요한 예외를 각각 검토하지 않았다면 스크립트를 꺼 두세요. |

신뢰할 수 있는 확인처: [npm install-scripts](https://docs.npmjs.com/cli/v11/commands/npm-install-scripts/), [install policy](https://docs.npmjs.com/cli/v11/commands/npm-install/), [CLI releases](https://github.com/npm/cli/releases), [pnpm approve-builds](https://pnpm.io/cli/approve-builds)와 [build settings](https://pnpm.io/settings#allowbuilds), [Yarn security](https://yarnpkg.com/features/security)와 [manifest](https://yarnpkg.com/configuration/manifest#dependenciesMeta).

**공급망 위생** (권고 감사로는 새로 악성화된 패키지를 잡지 못합니다):
- [ ] 프로젝트/워크스페이스 루트마다 권위 있는 락파일을 정확히 하나만 커밋하고, CI가 이를 다시 쓰지 않는다
- [ ] 심각/높음 발견 사항은 도달 가능성을 기준으로 분류하고, 보류에는 이유와 재검토 날짜를 둔다
- [ ] 강제 감사 수정(`npm audit fix --force` 또는 동등한 것)은 절대 자동으로 하지 않으며, 수정 diff와 변경 로그를 검토한다
- [ ] 매니저가 지원하는 곳에서는 레지스트리 서명/출처(provenance)를 검증한다
- [ ] 의존성 라이프사이클 스크립트는 처음 실행되기 전에 차단하고, 고정한 매니저의 네이티브 정책으로만 승인한다
- [ ] 새 의존성은 소유권, 유지보수, 릴리스 경과 기간, 출처, 전이 그래프, 타이포스쿼팅 여부를 검토한다

## AI / LLM 보안

LLM을 호출하는 모든 기능(챗봇, 요약기, 에이전트, RAG)에 적용합니다.

- [ ] 모델 출력을 신뢰할 수 없는 것으로 취급한다 — `eval`/SQL/셸/`innerHTML`/파일 경로에 절대 넣지 않는다
- [ ] 프롬프트 인젝션을 전제로 하며, 권한은 시스템 프롬프트가 아니라 코드에서 강제한다
- [ ] 비밀 값, 테넌트 간 데이터, 전체 시스템 프롬프트를 컨텍스트 창에 넣지 않는다
- [ ] 도구/에이전트 권한의 범위를 제한하고, 파괴적이거나 되돌릴 수 없는 작업은 확인을 요구한다
- [ ] 토큰, 속도, 재귀/루프 한도를 설정한다 (소비를 제한)

## 오류 처리

```typescript
// 프로덕션: 내부 정보 없는 일반적인 오류
res.status(500).json({
  error: { code: 'INTERNAL_ERROR', message: 'Something went wrong' }
});

// 프로덕션에서는 절대 쓰지 말 것:
res.status(500).json({
  error: err.message,
  stack: err.stack,         // 내부 정보를 노출한다
  query: err.sql,           // 데이터베이스 세부 정보를 노출한다
});
```

## OWASP Top 10 빠른 참조

번호는 [OWASP Top 10:2025](https://owasp.org/Top10/2025/)를 따릅니다. 2021년판은 같은 범주 여럿에 다른 번호를 썼으므로, 범주를 인용할 때는 연도를 함께 적으세요(`A06:2025`).

| # | 취약점 | 예방 |
|---|---|---|
| A01 | 접근 제어 실패 (이제 SSRF 포함) | 모든 엔드포인트에서 인증 확인, 소유권 검증, 서버 측 가져오기 URL 검증/허용 목록, 외부로 나가는 요청 제한 |
| A02 | 보안 설정 오류 | 보안 헤더, 최소 권한, 안전한 기본값 |
| A03 | 소프트웨어 공급망 실패 | 해당 생태계의 의존성 감사(`npm audit`, `pip-audit` 등), 의존성 최신 유지, 최소 의존성, 새 패키지와 설치 스크립트 검토 |
| A04 | 암호화 실패 | HTTPS, 강력한 해싱, 코드에 비밀 값 금지 |
| A05 | 인젝션 | 매개변수화된 쿼리, 입력 검증 |
| A06 | 안전하지 않은 설계 | 위협 모델링, 명세 주도 개발 |
| A07 | 인증 실패 | 강력한 비밀번호, 속도 제한, 세션 관리 |
| A08 | 소프트웨어 또는 데이터 무결성 실패 | 업데이트 검증, 서명된 산출물, 신뢰할 수 없는 데이터 역직렬화 금지 |
| A09 | 보안 로깅 및 경고 실패 | 보안 이벤트를 기록하고 경고하며, 비밀 값은 기록하지 않음 |
| A10 | 예외 상황의 잘못된 처리 | 실패 시 차단(fail closed), 모든 오류 경로 처리, 일반적인 오류 본문 |

## LLM용 OWASP Top 10 빠른 참조

LLM 기능이 있는 앱을 위한 것입니다. [OWASP GenAI Security Project](https://genai.owasp.org/llm-top-10/)를 참고하세요.

| ID | 위험 | 예방 |
|---|---|---|
| LLM01 | 프롬프트 인젝션 | 시스템 프롬프트를 경계로 믿지 말고, 권한은 코드에서 강제한다 |
| LLM02 | 민감 정보 노출 | 비밀 값/PII를 프롬프트에 넣지 않고, 출력을 필터링한다 |
| LLM03 | 공급망 | 모델, 데이터셋, 플러그인을 다른 의존성처럼 검증한다 |
| LLM04 | 데이터 및 모델 오염 | 신뢰할 수 있는 모델 출처를 쓰고 무결성을 검증하며, 파인튜닝과 RAG 데이터를 검증한다 |
| LLM05 | 부적절한 출력 처리 | 모델 출력을 신뢰할 수 없는 것으로 취급하고, 검증, 매개변수화, 인코딩한다 |
| LLM06 | 과도한 대리 권한 | 도구 권한 범위를 제한하고, 파괴적인 작업은 확인한다 |
| LLM07 | 시스템 프롬프트 유출 | 시스템 프롬프트가 유출될 수 있다고 가정하고, 비밀 값을 넣지 않는다 |
| LLM08 | 벡터 및 임베딩 취약점 | RAG 임베딩을 테넌트별로 분리하고, 인덱싱 전에 문서를 검증한다 |
| LLM09 | 허위 정보 | 인용으로 답변의 근거를 대고, 핵심 주장을 검증하며, 사람을 루프에 둔다 |
| LLM10 | 무제한 소비 | 토큰, 요청 속도, 루프/재귀 깊이에 상한을 둔다 |
