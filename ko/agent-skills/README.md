# Agent Skills

**AI 코딩 에이전트를 위한 프로덕션 수준의 엔지니어링 스킬.**

스킬은 시니어 엔지니어가 소프트웨어를 만들 때 쓰는 워크플로, 품질 관문, 모범 사례를 담고 있습니다. 이 스킬들은 AI 에이전트가 개발의 모든 단계에서 일관되게 따르도록 패키지로 묶여 있습니다.

<a href="https://trendshift.io/repositories/25200" target="_blank"><img src="https://trendshift.io/api/badge/repositories/25200" alt="addyosmani%2Fagent-skills | Trendshift" style="width: 250px; height: 55px;" width="250" height="55"/></a>

![Addy's Agent Skills](https://addyosmani.com/assets/images/addys-agent-skills.jpg)

```
  DEFINE          PLAN           BUILD          VERIFY         REVIEW          SHIP
 ┌──────┐      ┌──────┐      ┌──────┐      ┌──────┐      ┌──────┐      ┌──────┐
 │ Idea │ ───▶ │ Spec │ ───▶ │ Code │ ───▶ │ Test │ ───▶ │  QA  │ ───▶ │  Go  │
 │Refine│      │  PRD │      │ Impl │      │Debug │      │ Gate │      │ Live │
 └──────┘      └──────┘      └──────┘      └──────┘      └──────┘      └──────┘
  /spec          /plan          /build        /test         /review       /ship
```

---

## 명령

개발 수명 주기에 대응하는 슬래시 명령이 10개 있습니다. 각 명령은 알맞은 스킬을 자동으로 활성화합니다.

| 하는 일 | 명령 | 핵심 원칙 |
|-------------------|---------|---------------|
| 무엇을 만들지 정의 | `/spec` | 코드보다 명세가 먼저 |
| 어떻게 만들지 계획 | `/plan` | 작고 원자적인 작업 |
| 점진적으로 구축 | `/build` | 한 번에 한 조각씩 |
| 동작함을 증명 | `/test` | 테스트가 곧 증거 |
| 품질 기준 설정 | `/constraints` | 한 번 정하고 어디서나 강제 |
| 병합 전 검토 | `/review` | 코드 건강 개선 |
| 웹 성능 감사 | `/webperf` | 최적화하기 전에 측정 |
| 접근성 감사 | `/a11y` | 자동화는 연기 테스트일 뿐이며, 수동 검증이 감사를 완성한다 |
| 코드 단순화 | `/code-simplify` | 영리함보다 명료함 |
| 프로덕션 배포 | `/ship` | 빠를수록 안전하다 |

Claude Code에서는 이 명령들이 플러그인 명령으로 설치됩니다. `/review`처럼 내장 명령과 이름이 같다면 네임스페이스가 붙은 형태 `/agent-skills:review`를 사용하세요.

명세가 나온 뒤에는 수동 단계를 줄이고 싶으신가요? **`/build auto`**는 계획을 생성하고 모든 작업을 승인된 한 번의 흐름으로 구현합니다. 계획을 한 번 승인하면 이후에는 자율적으로 실행됩니다. 이것은 작업 *사이*에서 사람이 손을 거치는 단계를 없애는 것이지 검증을 없애는 것이 아닙니다. 모든 작업은 여전히 테스트 주도로 진행되고 개별적으로 커밋되며, 실패하거나 위험한 단계에서는 멈춥니다.

스킬은 지금 하는 일에 따라 자동으로 활성화되기도 합니다. API를 설계하면 `api-and-interface-design`이, UI를 만들면 `frontend-ui-engineering`이 트리거되는 식입니다.

---

## 빠른 시작

**가장 빠른 길: 어떤 에이전트든, 명령 하나로.** 오픈 소스 [skills CLI](https://github.com/vercel-labs/skills)는 70개 이상의 에이전트(Claude Code, Cursor, Codex, Copilot, Cline 등)에 설치합니다.

```bash
npx skills add addyosmani/agent-skills            # install all 26 skills
npx skills add addyosmani/agent-skills --list     # browse before installing
```

개별 스킬만 받을 수도 있습니다.

```bash
npx skills add addyosmani/agent-skills --skill code-review-and-quality   # five-axis review before merge
npx skills add addyosmani/agent-skills --skill interview-me              # requirements interrogation, one question at a time
npx skills add addyosmani/agent-skills --skill test-driven-development   # red-green-refactor, enforced
```

네이티브 연동을 선호하시나요? 아래에서 사용하는 도구를 고르세요.

<details>
<summary><b>Claude Code (권장)</b></summary>

**마켓플레이스 설치:**

```
/plugin marketplace add addyosmani/agent-skills
/plugin install agent-skills@addy-agent-skills
```

> **SSH 오류가 나나요?** 마켓플레이스는 저장소를 SSH로 복제합니다. GitHub에 SSH 키를 설정해 두지 않았다면 [SSH 키를 추가](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account)하거나, 마켓플레이스 추가 단계에서 전체 HTTPS URL을 사용해 HTTPS 복제를 강제하세요.
> ```bash
> /plugin marketplace add https://github.com/addyosmani/agent-skills.git
> /plugin install agent-skills@addy-agent-skills
> ```
>
> Windows나 macOS에서 `/plugin install`이 여전히 `git@github.com: Permission denied (publickey)`로 실패한다면, 하위 프로세스 복제에서 GitHub SSH URL이 HTTPS로 바뀌도록 Git을 한 번 설정하는 것이 권장 해결책입니다.
> ```bash
> git config --global url."https://github.com/".insteadOf git@github.com:
> ```

**로컬 / 개발:**

```bash
git clone https://github.com/addyosmani/agent-skills.git
claude --plugin-dir /path/to/agent-skills
```

</details>

<details>
<summary><b>Cursor</b></summary>

워크플로 스킬은 `.cursor/skills/`에(`agent-skills/skills/`에서 동기화), 짧은 정책은 `.cursor/rules/*.mdc`에 두세요. 스킬 전체를 규칙에 붙여 넣지 마세요. 두 디렉터리 모두 당신의 프로젝트에 있으며, 이 저장소는 `.cursor/` 폴더를 제공하지 않습니다. [docs/cursor-setup.md](docs/cursor-setup.md)를 보세요.

</details>

<details>
<summary><b>Antigravity CLI</b></summary>

스킬과 보조 에이전트를 위한 네이티브 플러그인으로 설치합니다. 영향을 받는 Antigravity CLI 릴리스에서는 기존 명령 TOML이 변환된 것으로 보고되지만 그 래퍼 명령은 발견되지 않으므로, 네임스페이스가 붙은 기반 스킬을 직접 호출하세요. [docs/antigravity-setup.md](docs/antigravity-setup.md#lifecycle-workflows-and-command-compatibility)를 보세요.

**저장소에서 설치:**

```bash
agy plugin install https://github.com/addyosmani/agent-skills.git
```

**로컬 복제본에서 설치:**

```bash
git clone https://github.com/addyosmani/agent-skills.git
agy plugin install ./agent-skills
```

</details>

<details>
<summary><b>Gemini CLI</b></summary>

자동 탐색을 위한 네이티브 스킬로 설치하거나, 지속적인 컨텍스트를 위해 `GEMINI.md`에 추가하세요. [docs/gemini-cli-setup.md](docs/gemini-cli-setup.md)를 보세요.

**저장소에서 설치:**

```bash
gemini skills install https://github.com/addyosmani/agent-skills.git --path skills
```

**로컬 복제본에서 설치:**

```bash
gemini skills install ./agent-skills/skills/
```

</details>

<details>
<summary><b>Windsurf</b></summary>

Windsurf 규칙 설정에 스킬 내용을 추가하세요. [docs/windsurf-setup.md](docs/windsurf-setup.md)를 보세요.

</details>

<details>
<summary><b>OpenCode</b></summary>

스킬을 `.opencode/skills/`(또는 `~/.config/opencode/skills/`)에 복사하고, 프로젝트 로컬 `AGENTS.md`를 추가하고, 에이전트 주도 실행에는 내장 `skill` 도구를 사용하세요. 선택 사항인 슬래시 명령은 `.opencode/commands/` 아래에 추가할 수 있습니다.

[docs/opencode-setup.md](docs/opencode-setup.md)를 보세요.

</details>

<details>
<summary><b>GitHub Copilot</b></summary>

`agents/`의 에이전트 정의를 Copilot 페르소나로, 스킬 내용은 `.github/copilot-instructions.md`에 사용하세요. 수명 주기 슬래시 명령(`/spec`, `/plan`, `/build`, `/test`, `/review`, `/ship`)은 Claude Code 명령이라 Copilot에는 나타나지 않으므로, 대신 스킬을 이름(`/spec-driven-development`, …)으로 호출하세요. [docs/copilot-setup.md](docs/copilot-setup.md)를 보세요.

독립 실행형 `copilot` CLI를 쓰시나요? 플러그인으로 설치하세요. [docs/copilot-cli-setup.md](docs/copilot-cli-setup.md)를 보세요.

</details>

<details>
  <summary><b>Kiro IDE & CLI </b></summary>
  Kiro용 스킬은 ".kiro/skills/" 아래에 있으며 프로젝트 수준이나 전역 수준에 저장할 수 있습니다. Kiro는 Agents.md도 지원합니다. Kiro 문서 https://kiro.dev/docs/skills/ 를 보세요.
</details>

<details>
<summary><b>Codex</b></summary>

네이티브 Codex 플러그인으로 설치합니다(Codex CLI v0.122 이상).

```bash
codex plugin marketplace add addyosmani/agent-skills
codex plugin add agent-skills@agent-skills
```

첫 번째 명령은 마켓플레이스를 등록하고, 두 번째 명령은 플러그인을 설치합니다. Codex는 `.codex-plugin/plugin.json`을 통해 루트 `skills/` 디렉터리를 직접 읽습니다. 설치한 뒤에는 채팅에서 `@`를 사용해 스킬을 호출하세요(예: `@spec-driven-development`). 로컬 설치와 문제 해결은 [docs/codex-setup.md](docs/codex-setup.md)를 보세요.

</details>

<details>
<summary><b>Command Code</b></summary>

내장 `cmd skills` 명령으로 네이티브 설치합니다. Command Code는 저장소를 복제하고, 모든 `SKILL.md`를 찾아서 `.commandcode/skills/`에 설치합니다.

```bash
cmd skills add addyosmani/agent-skills            # pick skills to install (project)
cmd skills add addyosmani/agent-skills --global   # install for all projects (~/.commandcode/skills/)
cmd skills add addyosmani/agent-skills -s spec-driven-development  # install a specific skill
```

설치된 스킬은 TUI 슬래시 메뉴에 나타납니다(예: `/spec-driven-development`). [docs/commandcode-setup.md](docs/commandcode-setup.md)를 보세요.

</details>

<details>
<summary><b>기타 에이전트</b></summary>

스킬은 평범한 마크다운이므로 시스템 프롬프트나 지침 파일을 받는 모든 에이전트에서 동작합니다. [docs/getting-started.md](docs/getting-started.md)를 보세요. 이 팩을 설치할 수 있지만 위에 나열되지 않은 호스트는 [docs/other-hosts.md](docs/other-hosts.md)에 있습니다.

</details>



---

## 도입

이미 설치하셨나요? 팩을 어떻게 도입할지는 코드베이스에 따라 다릅니다. **[도입 가이드](docs/adoption-guide.md)**는 두 가지 경로를 다룹니다. 처음 시작하는 프로젝트에서는 첫날부터 전체 수명 주기를 쓰는 경로, 기존 코드베이스에서는 검증을 앞세워 점진적으로 도입하는 경로입니다.

---

## 전체 스킬 26개

위의 명령은 진입점입니다. 이 팩에는 수명 주기 스킬 25개와 메타 스킬 `using-agent-skills`를 합쳐 모두 26개의 스킬이 있습니다. 각 스킬은 단계, 검증 관문, 착각 방지 표를 갖춘 구조화된 워크플로입니다. 어떤 스킬이든 직접 참조해서 쓸 수도 있습니다.

### 메타 - 어떤 스킬이 적용되는지 찾기

| 스킬 | 하는 일 | 사용 시점 |
|-------|-------------|----------|
| [using-agent-skills](skills/using-agent-skills/SKILL.md) | 들어온 작업을 알맞은 스킬 워크플로에 연결하고 공통 운영 규칙을 정의합니다 | 세션을 시작할 때, 또는 어떤 스킬이 적용되는지 결정할 때 |

### 정의 - 무엇을 만들지 명확히 하기

| 스킬 | 하는 일 | 사용 시점 |
|-------|-------------|----------|
| [interview-me](skills/interview-me/SKILL.md) | 한 번에 질문 하나씩 인터뷰해, 사용자가 원해야 한다고 생각하는 것이 아니라 실제로 원하는 것을 약 95% 확신이 설 때까지 끌어냅니다 | 요청이 불충분하게 명세되었거나, 사용자가 "interview me" / "grill me"를 호출할 때 |
| [idea-refine](skills/idea-refine/SKILL.md) | 구조화된 발산/수렴 사고로 모호한 아이디어를 구체적인 제안으로 바꿉니다 | 탐색이 필요한 대략적인 구상이 있을 때 |
| [spec-driven-development](skills/spec-driven-development/SKILL.md) | 코드를 쓰기 전에 목표, 명령, 구조, 코드 스타일, 테스트, 경계를 다루는 PRD를 작성합니다 | 새 프로젝트, 기능, 또는 중대한 변경을 시작할 때 |
| [constraint-driven-development](skills/constraint-driven-development/SKILL.md) | 합리적인 기본 임계값과 함께 품질 기준을 인터뷰하고, CONSTRAINTS.md를 쓰고, 비용에 따라 각 검사의 위치를 정하고, 에이전트가 검사를 무음 처리하거나 테스트를 건너뛰어 통과시키는 것을 잡아냅니다 | 문서화된 기준이 없거나, 에이전트가 아무도 읽지 못할 만큼 많은 양을 만들어 낼 때 |

### 계획 - 잘게 나누기

| 스킬 | 하는 일 | 사용 시점 |
|-------|-------------|----------|
| [planning-and-task-breakdown](skills/planning-and-task-breakdown/SKILL.md) | 명세를 인수 기준과 의존성 순서를 갖춘, 작고 검증 가능한 작업으로 분해합니다 | 명세가 있고 구현할 수 있는 단위가 필요할 때 |

### 구축 - 코드 작성

| 스킬 | 하는 일 | 사용 시점 |
|-------|-------------|----------|
| [incremental-implementation](skills/incremental-implementation/SKILL.md) | 얇은 수직 조각 - 구현, 테스트, 검증, 커밋. 기능 플래그, 안전한 기본값, 롤백하기 쉬운 변경 | 파일 하나보다 많이 건드리는 모든 변경 |
| [test-driven-development](skills/test-driven-development/SKILL.md) | Red-Green-Refactor, 테스트 피라미드(80/15/5), 테스트 크기, DRY보다 DAMP, Beyonce Rule, 브라우저 테스트 | 로직을 구현하거나, 버그를 고치거나, 동작을 바꿀 때 |
| [context-engineering](skills/context-engineering/SKILL.md) | 에이전트에게 알맞은 정보를 알맞은 때에 제공합니다 - 규칙 파일, 컨텍스트 패킹, MCP 연동 | 세션을 시작하거나, 작업을 바꾸거나, 출력 품질이 떨어질 때 |
| [source-driven-development](skills/source-driven-development/SKILL.md) | 모든 프레임워크 결정을 공식 문서에 근거해 내립니다 - 검증하고, 출처를 인용하고, 검증되지 않은 것을 표시합니다 | 어떤 프레임워크나 라이브러리든 권위 있고 출처가 인용된 코드를 원할 때 |
| [doubt-driven-development](skills/doubt-driven-development/SKILL.md) | 사소하지 않은 모든 결정을 진행 중에 새로운 컨텍스트에서 적대적으로 검토합니다 - CLAIM → EXTRACT → DOUBT → RECONCILE → STOP, 사용자가 허락한 경우의 교차 모델 에스컬레이션은 선택 사항 | 위험이 클 때(프로덕션, 보안, 되돌릴 수 없는 작업), 낯선 코드를 다룰 때, 또는 자신 있어 보이는 출력을 나중에 디버깅하는 것보다 지금 검증하는 쪽이 쌀 때 |
| [frontend-ui-engineering](skills/frontend-ui-engineering/SKILL.md) | 컴포넌트 아키텍처, 디자인 시스템, 상태 관리, 반응형 디자인, WCAG 2.1 AA 접근성 | 사용자용 인터페이스를 만들거나 수정할 때 |
| [api-and-interface-design](skills/api-and-interface-design/SKILL.md) | 계약 우선 설계, Hyrum의 법칙, One-Version Rule, 오류 의미 체계, 경계 검증 | API, 모듈 경계, 공개 인터페이스를 설계할 때 |

### 검증 - 동작함을 증명하기

| 스킬 | 하는 일 | 사용 시점 |
|-------|-------------|----------|
| [browser-testing-with-devtools](skills/browser-testing-with-devtools/SKILL.md) | 실시간 런타임 데이터를 위한 Chrome DevTools MCP - DOM 검사, 콘솔 로그, 네트워크 트레이스, 성능 프로파일링 | 브라우저에서 실행되는 것을 만들거나 디버깅할 때 |
| [debugging-and-error-recovery](skills/debugging-and-error-recovery/SKILL.md) | 다섯 단계 분류: 재현, 위치 특정, 축소, 수정, 방어. 라인 정지 규칙, 안전한 폴백 | 테스트가 실패하거나, 빌드가 깨지거나, 동작이 예상과 다를 때 |

### 검토 - 병합 전 품질 관문

| 스킬 | 하는 일 | 사용 시점 |
|-------|-------------|----------|
| [code-review-and-quality](skills/code-review-and-quality/SKILL.md) | 다섯 축 검토, 변경 크기 조정(약 100줄), 심각도 라벨(Nit/Optional/FYI), 검토 속도 규범, 분할 전략 | 어떤 변경이든 병합하기 전에 |
| [code-simplification](skills/code-simplification/SKILL.md) | Chesterton's Fence, Rule of 500, 정확한 동작을 유지하면서 복잡도를 줄입니다 | 코드는 동작하지만 읽거나 유지보수하기가 필요 이상으로 어려울 때 |
| [security-and-hardening](skills/security-and-hardening/SKILL.md) | OWASP Top 10 예방, 인증 패턴, 비밀 값 관리, 의존성 감사, 3단계 경계 체계 | 사용자 입력, 인증, 데이터 저장, 외부 연동을 다룰 때 |
| [performance-optimization](skills/performance-optimization/SKILL.md) | 측정 우선 접근 - Core Web Vitals 목표, 프로파일링 워크플로, 번들 분석, 안티패턴 탐지 | 성능 요구 사항이 있거나 회귀(regression)가 의심될 때 |
| [accessibility-engineering](skills/accessibility-engineering/SKILL.md) | 기존 인터페이스가 WCAG 2.2 AA를 충족하는지 감사하고 발견된 위반을 바로잡습니다 - axe-core와 pa11y 명령, 키보드와 스크린 리더 테스트, 심각도 분류 | 출시 전에 페이지나 컴포넌트의 접근성을 감사할 때 |

### 배포 - 자신 있게 배포하기

| 스킬 | 하는 일 | 사용 시점 |
|-------|-------------|----------|
| [git-workflow-and-versioning](skills/git-workflow-and-versioning/SKILL.md) | 트렁크 기반 개발, 원자적 커밋, 변경 크기 조정(약 100줄), 커밋을 저장 지점으로 삼는 패턴 | 코드를 변경할 때(항상) |
| [ci-cd-and-automation](skills/ci-cd-and-automation/SKILL.md) | Shift Left, 빠를수록 안전하다, 기능 플래그, 품질 관문 파이프라인, 실패 피드백 루프 | 빌드와 배포 파이프라인을 설정하거나 수정할 때 |
| [deprecation-and-migration](skills/deprecation-and-migration/SKILL.md) | 코드를 부채로 보는 관점, 강제 대 권고 지원 중단, 마이그레이션 패턴, 좀비 코드 제거 | 오래된 시스템을 제거하거나, 사용자를 이전하거나, 기능을 종료할 때 |
| [documentation-and-adrs](skills/documentation-and-adrs/SKILL.md) | 아키텍처 결정 기록(ADR), API 문서, 인라인 문서화 기준 - *왜*를 문서화합니다 | 아키텍처 결정을 내리거나, API를 바꾸거나, 기능을 출시할 때 |
| [observability-and-instrumentation](skills/observability-and-instrumentation/SKILL.md) | 구조화된 로깅, RED 지표, OpenTelemetry 트레이싱, 증상 기반 알림 - 만들면서 계측합니다 | 텔레메트리를 추가하거나, 프로덕션에서 실행되는 무언가를 출시할 때 |
| [shipping-and-launch](skills/shipping-and-launch/SKILL.md) | 출시 전 체크리스트, 기능 플래그 수명 주기, 단계별 롤아웃, 롤백 절차, 모니터링 설정 | 프로덕션 배포를 준비할 때 |

---

## 에이전트 페르소나

표적 검토를 위해 미리 구성된 전문가 페르소나입니다.

| 에이전트 | 역할 | 관점 |
|-------|------|-------------|
| [code-reviewer](agents/code-reviewer.md) | 시니어 스태프 엔지니어 | "스태프 엔지니어가 이것을 승인하겠는가?"라는 기준의 다섯 축 코드 검토 |
| [test-engineer](agents/test-engineer.md) | QA 전문가 | 테스트 전략, 커버리지 분석, Prove-It 패턴 |
| [security-auditor](agents/security-auditor.md) | 보안 엔지니어 | 취약점 탐지, 위협 모델링, OWASP 평가 |
| [web-performance-auditor](agents/web-performance-auditor.md) | 웹 성능 엔지니어 | Quick/Deep 모드와 지표 정직성 규칙을 갖춘 Core Web Vitals 감사. `/webperf`로 실행합니다 |
| [accessibility-auditor](agents/accessibility-auditor.md) | 접근성 엔지니어 | 점수표와 실제 사용자 영향에 따라 순위를 매긴 발견 사항을 담은 WCAG 2.2 AA 감사. `/a11y`로 실행합니다 |

결정 매트릭스, 오케스트레이션 규칙, 페르소나가 스킬 및 슬래시 명령과 어떻게 조합되는지는 [docs/agents.md](docs/agents.md)를 보세요.

---

## 참고 체크리스트

스킬이 필요할 때 가져다 쓰는 빠른 참고 자료입니다.

| 참고 자료 | 다루는 내용 |
|-----------|--------|
| [definition-of-done.md](references/definition-of-done.md) | 작업별 인수 기준과 대비되는, 모든 변경이 통과해야 하는 프로젝트 전반의 상시 기준 |
| [testing-patterns.md](references/testing-patterns.md) | 테스트 구조, 이름 짓기, 목킹, React/API/E2E 예시, 안티패턴(JavaScript/TypeScript) |
| [security-checklist.md](references/security-checklist.md) | 커밋 전 점검, 인증, 입력 검증, 헤더, CORS, OWASP Top 10 |
| [performance-checklist.md](references/performance-checklist.md) | Core Web Vitals 목표, 프런트엔드/백엔드 체크리스트, 측정 명령 |
| [accessibility-checklist.md](references/accessibility-checklist.md) | 키보드 탐색, 스크린 리더, 시각 디자인, ARIA, 테스트 도구 |
| [observability-checklist.md](references/observability-checklist.md) | 온콜 질문, 구조화된 로깅, RED/USE 지표, 트레이싱, 증상 기반 알림, 출시 전 관문 |
| [orchestration-patterns.md](references/orchestration-patterns.md) | 권장하는 다중 페르소나 오케스트레이션 패턴, 안티패턴, "페르소나는 페르소나를 호출하지 않는다" 규칙 |

---

## 스킬이 동작하는 방식

모든 스킬은 일관된 구조를 따릅니다.

```
┌─────────────────────────────────────────────────┐
│  SKILL.md                                       │
│                                                 │
│  ┌─ Frontmatter ─────────────────────────────┐  │
│  │ name: lowercase-hyphen-name               │  │
│  │ description: Guides agents through [task].│  │
│  │              Use when…                    │  │
│  └───────────────────────────────────────────┘  │                                                                                                
│  Overview         → What this skill does        │
│  When to Use      → Triggering conditions       │
│  Process          → Step-by-step workflow       │
│  Rationalizations → Excuses + rebuttals         │
│  Red Flags        → Signs something's wrong     │
│  Verification     → Evidence requirements       │
└─────────────────────────────────────────────────┘
```

**핵심 설계 선택:**

- **산문이 아니라 절차.** 스킬은 에이전트가 읽는 참고 문서가 아니라 따르는 워크플로입니다. 각 스킬에는 단계, 점검 지점, 종료 기준이 있습니다.
- **착각 방지.** 모든 스킬에는 에이전트가 단계를 건너뛰려고 쓰는 흔한 핑계(예: "테스트는 나중에 추가하겠다")와 문서화된 반박이 담긴 표가 있습니다.
- **검증은 타협할 수 없습니다.** 모든 스킬은 증거 요건으로 끝납니다. 통과한 테스트, 빌드 출력, 런타임 데이터가 그것입니다. "맞는 것 같다"는 결코 충분하지 않습니다.
- **점진적 공개.** `SKILL.md`가 진입점입니다. 보조 참고 자료는 필요할 때만 로드되므로 토큰 사용량이 최소로 유지됩니다.

---

## 프로젝트 구조

이식 가능한 핵심은 공유 디렉터리에 둡니다. 호스트별 경로는 그 도구의 네이티브 탐색 관례이지 브랜드 별칭이 아닙니다. 이름을 바꾸거나 합치면 정확히 그 위치를 스캔하는 도구가 깨집니다.

| 계층 / 소비자 | 저장소 경로 | 목적 |
|---|---|---|
| 공유 워크플로 핵심 | `skills/`(스킬 26개) | 모든 연동이 사용하는 이식 가능한 `SKILL.md` 워크플로 |
| 공유 검토 자료 | `agents/`(페르소나 5개), `references/`(체크리스트 7개) | 저장소 전체를 설치할 때 함께 제공되는 전문 검토자와 팩 수준의 체크리스트 |
| Claude Code 어댑터 | `.claude/commands/`(명령 10개), `.claude-plugin/`, `hooks/` | 슬래시 명령 래퍼, 마켓플레이스 메타데이터, 수명 주기 훅 |
| Gemini CLI 어댑터 | `.gemini/commands/`(명령 10개) | Gemini 네이티브 TOML 명령 래퍼 |
| Antigravity CLI 어댑터 | `commands/`(명령 10개), `plugin.json` | 기존 TOML 래퍼와 루트 플러그인 매니페스트. [알려진 래퍼 제한](docs/antigravity-setup.md#lifecycle-workflows-and-command-compatibility)을 보세요 |
| Codex 어댑터 | `.codex-plugin/`, `.agents/plugins/` | Codex 플러그인 메타데이터와 마켓플레이스 등록. Codex는 `skills/`를 직접 사용합니다 |
| GitHub Copilot CLI 어댑터 | `plugin.json` | 루트 플러그인 메타데이터. Copilot CLI는 관례에 따라 `skills/`를 찾으며 수명 주기 래퍼는 등록하지 않습니다 |
| 기여자 도구 | `scripts/`, `evals/`(케이스 파일 26개), `.github/workflows/` | 검증, 라우팅 평가, CI |
| 문서 | `docs/` | 범용 안내와 도구별 설정 가이드 |

체크인된 어댑터 디렉터리가 없는 도구는 공유 `skills/` 핵심을 자기 네이티브 위치에 설치하거나 복사합니다. [빠른 시작](#빠른-시작)에 지원하는 각 호스트의 설정 가이드가 링크되어 있습니다.

---

## 왜 Agent Skills인가?

AI 코딩 에이전트는 기본적으로 가장 짧은 길을 택하고, 그것은 대개 명세, 테스트, 보안 검토, 그리고 소프트웨어를 믿을 만하게 만드는 관행을 건너뛰는 것을 뜻합니다. Agent Skills는 시니어 엔지니어가 프로덕션 코드에 쏟는 것과 같은 규율을 강제하는 구조화된 워크플로를 에이전트에게 제공합니다.

각 스킬에는 힘들게 얻은 엔지니어링 판단이 담겨 있습니다. *언제* 명세를 쓸지, *무엇을* 테스트할지, *어떻게* 검토할지, *언제* 출시할지입니다. 이것들은 일반적인 프롬프트가 아니라, 프로덕션 품질의 작업과 프로토타입 품질의 작업을 가르는 확고한 의견을 가진 절차 중심 워크플로입니다.

스킬에는 [Software Engineering at Google](https://abseil.io/resources/swe-book)과 Google의 [엔지니어링 관행 가이드](https://google.github.io/eng-practices/)의 개념을 포함해 Google 엔지니어링 문화의 모범 사례가 녹아 있습니다. API 설계의 Hyrum의 법칙, 테스트의 Beyonce Rule과 테스트 피라미드, 코드 검토의 변경 크기 조정과 검토 속도 규범, 단순화의 Chesterton's Fence, git 워크플로의 트렁크 기반 개발, CI/CD의 Shift Left와 기능 플래그, 그리고 코드를 부채로 보는 전용 지원 중단 스킬이 있습니다. 이것들은 추상적인 원칙이 아니라, 에이전트가 따르는 단계별 워크플로에 직접 내장되어 있습니다.

---

## 다른 것과의 비교

이것이 [Superpowers](https://github.com/obra/superpowers)나 [Matt Pocock의 스킬](https://github.com/mattpocock/skills)과 어떻게 다른지 궁금하신가요? 세 가지가 어떻게 다르게 만들어졌고 언제 무엇을 골라야 하는지를 솔직하게 나란히 살펴본 **[docs/comparison.md](docs/comparison.md)**를 보세요. 통제된 [직접 대결 실험](https://www.linkedin.com/pulse/superpowers-vs-agent-skills-faster-shipping-safer-reasoning-om-mishra-dzakf/) 링크도 있습니다.

---

## 기여

스킬은 **구체적**(막연한 조언이 아니라 실행 가능한 단계)이고, **검증 가능**(증거 요건이 있는 명확한 종료 기준)이고, **실전에서 검증**(실제 워크플로에 기반)되고, **최소한**(에이전트를 안내하는 데 필요한 것만)이어야 합니다.

형식 명세는 [docs/skill-anatomy.md](docs/skill-anatomy.md)를, 지침은 [CONTRIBUTING.md](CONTRIBUTING.md)를, 이식 가능한 `SKILL.md` 머리말을 깨뜨리지 않고 모델 라우팅, 도구 제한 등 에이전트별 런타임 제어를 적용하는 방법은 [docs/advanced-per-agent-configuration.md](docs/advanced-per-agent-configuration.md)를 보세요.

---

## 팀

agent-skills는 다음 사람들이 만들고 유지합니다.

| | 이름 | GitHub | 역할 |
|---|------|--------|------|
| <img src="https://github.com/addyosmani.png?size=120" width="60" height="60" alt="Addy Osmani"> | **Addy Osmani** | [@addyosmani](https://github.com/addyosmani) | 창시자 |
| <img src="https://github.com/federicobartoli.png?size=120" width="60" height="60" alt="Federico Bartoli"> | **Federico Bartoli** | [@federicobartoli](https://github.com/federicobartoli) | 협력자 |
| <img src="https://github.com/nucliweb.png?size=120" width="60" height="60" alt="Joan León"> | **Joan León** | [@nucliweb](https://github.com/nucliweb) | 협력자 |

---

## 라이선스

MIT - 이 스킬들을 여러분의 프로젝트, 팀, 도구에서 자유롭게 사용하세요.
