---
name: ci-cd-and-automation
description: CI/CD 파이프라인 설정을 자동화합니다. 빌드 및 배포 파이프라인을 구축하거나 수정할 때 사용합니다. 품질 게이트를 자동화하거나, CI에서 테스트 러너를 구성하거나, 배포 전략을 수립해야 할 때 사용합니다.
---

# CI/CD와 자동화

## 개요

품질 게이트를 자동화하여, 테스트·린트·타입 검사·빌드를 통과하지 못한 변경이 프로덕션에 도달하지 못하게 합니다. CI/CD는 다른 모든 스킬을 강제하는 장치입니다. 사람과 에이전트가 놓치는 것을 잡아내며, 그것도 모든 변경에 대해 일관되게 해냅니다.

**왼쪽으로 이동(Shift Left):** 문제를 파이프라인의 가능한 한 이른 단계에서 잡습니다. 린트 단계에서 잡은 버그는 몇 분이면 해결되지만, 같은 버그를 프로덕션에서 잡으면 몇 시간이 듭니다. 검사를 상류로 옮기십시오. 테스트 전에 정적 분석, 스테이징 전에 테스트, 프로덕션 전에 스테이징을 두십시오.

**빠를수록 안전하다(Faster is Safer):** 배치를 작게 하고 릴리스를 자주 하면 위험이 늘지 않고 줄어듭니다. 변경 3개짜리 배포는 30개짜리보다 디버깅하기 쉽습니다. 릴리스를 자주 하면 릴리스 과정 자체에 대한 신뢰가 쌓입니다.

## 사용 시점

- 새 프로젝트의 CI 파이프라인을 구축할 때
- 자동화된 검사를 추가하거나 수정할 때
- 배포 파이프라인을 구성할 때
- 변경이 자동 검증을 촉발해야 할 때
- CI 실패를 디버깅할 때

## 품질 게이트 파이프라인

모든 변경은 병합 전에 다음 게이트를 거칩니다.

```
Pull Request Opened
    │
    ▼
┌─────────────────┐
│   LINT CHECK     │  eslint, prettier
│   ↓ pass         │
│   TYPE CHECK     │  tsc --noEmit
│   ↓ pass         │
│   UNIT TESTS     │  jest/vitest
│   ↓ pass         │
│   BUILD          │  npm run build
│   ↓ pass         │
│   INTEGRATION    │  API/DB tests
│   ↓ pass         │
│   E2E (optional) │  Playwright/Cypress
│   ↓ pass         │
│   SECURITY AUDIT │  npm audit
│   ↓ pass         │
│   BUNDLE SIZE    │  bundlesize check
└─────────────────┘
    │
    ▼
  Ready for review
```

**어떤 게이트도 건너뛸 수 없습니다.** 린트가 실패하면 규칙을 끄지 말고 린트 문제를 고치십시오. 테스트가 실패하면 테스트를 건너뛰지 말고 코드를 고치십시오.

## GitHub Actions 구성

### 기본 CI 파이프라인

```yaml
# .github/workflows/ci.yml
name: CI

on:
  pull_request:
    branches: [main]
  push:
    branches: [main]

jobs:
  quality:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6

      - uses: actions/setup-node@v6
        with:
          node-version: '22'
          cache: 'npm'

      - name: Install dependencies
        run: npm ci

      - name: Lint
        run: npm run lint

      - name: Type check
        run: npx tsc --noEmit

      - name: Test
        run: npm test -- --coverage

      - name: Build
        run: npm run build

      - name: Security audit
        run: npm audit --audit-level=high
```

### 데이터베이스 통합 테스트 포함

```yaml
  integration:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:16
        env:
          POSTGRES_DB: testdb
          POSTGRES_USER: ci_user
          POSTGRES_PASSWORD: ${{ secrets.CI_DB_PASSWORD }}
        ports:
          - 5432:5432
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5

    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-node@v6
        with:
          node-version: '22'
          cache: 'npm'
      - run: npm ci
      - name: Run migrations
        run: npx prisma migrate deploy
        env:
          DATABASE_URL: postgresql://ci_user:${{ secrets.CI_DB_PASSWORD }}@localhost:5432/testdb
      - name: Integration tests
        run: npm run test:integration
        env:
          DATABASE_URL: postgresql://ci_user:${{ secrets.CI_DB_PASSWORD }}@localhost:5432/testdb
```

> **참고:** CI 전용 테스트 데이터베이스라 하더라도 자격 증명을 하드코딩하지 말고 GitHub Secrets를 사용하십시오. 그래야 좋은 습관이 들고, 테스트용 자격 증명이 다른 맥락에서 실수로 재사용되는 일을 막을 수 있습니다.

### E2E 테스트

```yaml
  e2e:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-node@v6
        with:
          node-version: '22'
          cache: 'npm'
      - run: npm ci
      - name: Install Playwright
        run: npx playwright install --with-deps chromium
      - name: Build
        run: npm run build
      - name: Run E2E tests
        run: npx playwright test
      - uses: actions/upload-artifact@v6
        if: failure()
        with:
          name: playwright-report
          path: playwright-report/
```

## CI 실패를 에이전트에게 되먹임하기

AI 에이전트와 함께 쓰는 CI의 힘은 피드백 루프에 있습니다. CI가 실패하면 다음과 같이 합니다.

```
CI fails
    │
    ▼
Copy the failure output
    │
    ▼
Feed it to the agent:
"The CI pipeline failed with this error:
[paste specific error]
Fix the issue and verify locally before pushing again."
    │
    ▼
Agent fixes → pushes → CI runs again
```

**핵심 패턴:**

```
Lint failure → Agent runs `npm run lint -- --fix` and commits
Type error  → Agent reads the error location and fixes the type
Test failure → Agent follows debugging-and-error-recovery skill
Build error → Agent checks config and dependencies
```

## 배포 전략

### 프리뷰 배포

모든 PR은 수동 테스트를 위한 프리뷰 배포를 받습니다.

```yaml
# Deploy preview on PR (Vercel/Netlify/etc.)
deploy-preview:
  runs-on: ubuntu-latest
  if: github.event_name == 'pull_request'
  steps:
    - uses: actions/checkout@v6
    - name: Deploy preview
      run: npx vercel --token=${{ secrets.VERCEL_TOKEN }}
```

### 기능 플래그

기능 플래그는 배포와 릴리스를 분리합니다. 미완성이거나 위험한 기능을 플래그 뒤에 두고 배포하면 다음이 가능합니다.

- **활성화하지 않은 채로 코드를 출시합니다.** main에 일찍 병합하고, 준비되면 켭니다.
- **재배포 없이 롤백합니다.** 코드를 되돌리는 대신 플래그를 끕니다.
- **새 기능을 카나리 방식으로 내보냅니다.** 사용자의 1%에게 켜고, 10%, 100% 순으로 늘립니다.
- **A/B 테스트를 합니다.** 기능이 있을 때와 없을 때의 동작을 비교합니다.

```typescript
// Simple feature flag pattern
if (featureFlags.isEnabled('new-checkout-flow', { userId })) {
  return renderNewCheckout();
}
return renderLegacyCheckout();
```

**플래그 수명 주기:** 생성 → 테스트용으로 활성화 → 카나리 → 전체 롤아웃 → 플래그와 죽은 코드 제거. 영원히 남아 있는 플래그는 기술 부채가 되므로, 만들 때 정리 날짜를 정해 두십시오.

### 단계적 롤아웃

```
PR merged to main
    │
    ▼
  Staging deployment (auto)
    │ Manual verification
    ▼
  Production deployment (manual trigger or auto after staging)
    │
    ▼
  Monitor for errors (15-minute window)
    │
    ├── Errors detected → Rollback
    └── Clean → Done
```

### 롤백 계획

모든 배포는 되돌릴 수 있어야 합니다.

```yaml
# Manual rollback workflow
name: Rollback
on:
  workflow_dispatch:
    inputs:
      version:
        description: 'Version to rollback to'
        required: true

jobs:
  rollback:
    runs-on: ubuntu-latest
    steps:
      - name: Rollback deployment
        env:
          VERSION: ${{ inputs.version }}
          VERCEL_TOKEN: ${{ secrets.VERCEL_TOKEN }}
        run: |
          # 지정한 이전 버전을 배포합니다. 입력값은 env로 전달하고,
          # 스크립트에 직접 끼워 넣지 마십시오(셸 인젝션). 러너에는
          # Vercel 로그인이 없으므로 CLI에 토큰을 명시적으로 줘야 합니다.
          npx vercel rollback "$VERSION" --token "$VERCEL_TOKEN" --yes
```

## 환경 관리

```
.env.example       → Committed (template for developers)
.env                → NOT committed (local development)
.env.test           → Committed (test environment, no real secrets)
CI secrets          → Stored in GitHub Secrets / vault
Production secrets  → Stored in deployment platform / vault
```

CI에는 프로덕션 시크릿이 절대 있어서는 안 됩니다. CI 테스트용 시크릿은 따로 사용하십시오.

## CI를 넘어선 자동화

### Dependabot / Renovate

```yaml
# .github/dependabot.yml
version: 2
updates:
  - package-ecosystem: npm
    directory: /
    schedule:
      interval: weekly
    open-pull-requests-limit: 5
```

### 빌드 담당자(Build Cop) 역할

CI를 녹색으로 유지할 책임자를 지정합니다. 빌드가 깨지면 고치거나 되돌리는 것은 깨뜨린 변경을 만든 사람이 아니라 빌드 담당자의 일입니다. 그래야 모두가 다른 누군가가 고치겠거니 하는 사이에 깨진 빌드가 쌓이는 일을 막을 수 있습니다.

### PR 검사

- **필수 검토:** 병합 전에 최소 1건의 승인
- **필수 상태 검사:** 병합 전에 CI 통과
- **브랜치 보호:** main에 강제 푸시 금지
- **자동 병합:** 모든 검사를 통과하고 승인되면 자동으로 병합

## CI 최적화

파이프라인이 10분을 넘으면 효과가 큰 순서대로 다음 전략을 적용하십시오.

```
Slow CI pipeline?
├── Cache dependencies
│   └── Use the setup-node cache option (or actions/cache) for the package manager cache, not node_modules
├── Run jobs in parallel
│   └── Split lint, typecheck, test, build into separate parallel jobs
├── Only run what changed
│   └── Use path filters to skip unrelated jobs (e.g., skip e2e for docs-only PRs)
├── Use matrix builds
│   └── Shard test suites across multiple runners
├── Optimize the test suite
│   └── Remove slow tests from the critical path, run them on a schedule instead
└── Use larger runners
    └── GitHub-hosted larger runners or self-hosted for CPU-heavy builds
```

**예시: 캐싱과 병렬 실행**
```yaml
jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-node@v6
        with: { node-version: '22', cache: 'npm' }
      - run: npm ci
      - run: npm run lint

  typecheck:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-node@v6
        with: { node-version: '22', cache: 'npm' }
      - run: npm ci
      - run: npx tsc --noEmit

  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-node@v6
        with: { node-version: '22', cache: 'npm' }
      - run: npm ci
      - run: npm test -- --coverage
```

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|---|---|
| "CI가 너무 느리다" | 건너뛰지 말고 파이프라인을 최적화하십시오(아래 CI 최적화 참고). 5분짜리 파이프라인이 몇 시간의 디버깅을 막아 줍니다. |
| "이 변경은 사소하니 CI는 건너뛰자" | 사소한 변경도 빌드를 깨뜨립니다. 어차피 사소한 변경에는 CI도 빠르게 끝납니다. |
| "테스트가 불안정(flaky)하니 그냥 다시 돌리자" | 불안정한 테스트는 진짜 버그를 가리고 모두의 시간을 낭비합니다. 불안정성을 고치십시오. |
| "CI는 나중에 추가하자" | CI 없는 프로젝트는 깨진 상태가 쌓입니다. 첫날에 구축하십시오. |
| "수동 테스트면 충분하다" | 수동 테스트는 확장되지 않고 반복할 수도 없습니다. 자동화할 수 있는 것은 자동화하십시오. |

## 위험 신호

- 프로젝트에 CI 파이프라인이 없음
- CI 실패를 무시하거나 알림을 꺼 둠
- 파이프라인을 통과시키려고 CI에서 테스트를 비활성화함
- 스테이징 검증 없이 프로덕션에 배포함
- 롤백 수단이 없음
- 시크릿이 코드나 CI 설정 파일에 저장됨(시크릿 매니저가 아님)
- CI 시간이 긴데도 최적화 노력이 없음

## 검증

CI를 구축하거나 수정한 뒤에는 다음을 확인하십시오.

- [ ] 모든 품질 게이트(린트, 타입, 테스트, 빌드, 감사)가 갖춰져 있다
- [ ] 파이프라인이 모든 PR과 main으로의 푸시마다 실행된다
- [ ] 실패하면 병합이 차단된다(브랜치 보호가 구성되어 있다)
- [ ] CI 결과가 개발 루프로 되먹임된다
- [ ] 시크릿이 코드가 아닌 시크릿 매니저에 저장되어 있다
- [ ] 배포에 롤백 수단이 있다
- [ ] 테스트 스위트에 대해 파이프라인이 10분 이내에 실행된다
