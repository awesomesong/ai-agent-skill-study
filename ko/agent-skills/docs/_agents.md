# 에이전트 페르소나

하나의 역할을 하나의 관점으로 수행하는 전문가 페르소나입니다. 각 페르소나는 하네스(Claude Code, Cursor, Copilot 등)가 시스템 프롬프트로 사용하는 Markdown 파일입니다.

| 페르소나 | 역할 | 적합한 용도 |
|---------|------|----------|
| [code-reviewer](../agents/code-reviewer.md) | 시니어 스태프 엔지니어 | 머지 전 5축 검토 |
| [security-auditor](../agents/security-auditor.md) | 보안 엔지니어 | 취약점 탐지, OWASP 방식 감사 |
| [test-engineer](../agents/test-engineer.md) | QA 엔지니어 | 테스트 전략, 커버리지 분석, Prove-It 패턴 |
| [web-performance-auditor](../agents/web-performance-auditor.md) | 웹 성능 엔지니어 | Core Web Vitals 감사, 로딩·렌더링·네트워크 분석 |
| [accessibility-auditor](../agents/accessibility-auditor.md) | 접근성 엔지니어 | WCAG 2.2 AA 준수 감사, 키보드와 스크린 리더 검토, 대비 |

## 페르소나, 스킬, 명령의 관계

각각 고유한 일을 하는 세 개의 층이 있습니다.

| 층 | 무엇인가 | 예시 | 구성에서의 역할 |
|-------|-----------|---------|------------------|
| **스킬** | 단계와 종료 기준이 있는 워크플로 | `code-review-and-quality` | *어떻게* — 페르소나나 명령 안에서 호출됩니다 |
| **페르소나** | 관점과 출력 형식이 있는 역할 | `code-reviewer` | *누가* — 관점을 취하고 보고서를 냅니다 |
| **명령** | 사용자에게 보이는 진입점 | `/review`, `/ship` | *언제* — 페르소나와 스킬을 조합합니다 |

오케스트레이터는 사용자(또는 슬래시 명령)입니다. **페르소나는 다른 페르소나를 호출하지 않습니다.** 스킬은 페르소나의 워크플로 안에서 반드시 거치는 단계입니다.

## 각각 언제 쓰는가

### 페르소나 직접 호출
현재 변경에 대해 하나의 관점이 필요하고 사용자가 과정에 함께 있을 때 고릅니다.

- "Review this PR" → `code-reviewer`를 직접 호출
- "Are there security issues in `auth.ts`?" → `security-auditor`를 직접 호출
- "What tests are missing for the checkout flow?" → `test-engineer`를 직접 호출
- "Audit Core Web Vitals on the product page" → `web-performance-auditor`를 직접 호출
- "Is this page usable with a screen reader?" → `accessibility-auditor`를 직접 호출

### 슬래시 명령(뒤에 페르소나 하나)
매번 다시 설명해야 하는 반복 가능한 워크플로가 있을 때 고릅니다.

- `/webperf` → 웹 앱의 성능 중심 감사를 위해 `web-performance-auditor`를 감쌉니다
- `/a11y` → WCAG 2.2 AA 감사를 위해 `accessibility-auditor`를 감쌉니다

`/review`와 `/test`는 페르소나를 감싸는 명령이 아닙니다. 대화의 컨텍스트가 있는 메인 세션에서 `code-review-and-quality`와 `test-driven-development` 스킬을 실행합니다. 새 컨텍스트에서 `code-reviewer`나 `test-engineer`를 쓰려면 페르소나를 직접 호출하거나 `/ship`을 실행하세요.

### 슬래시 명령(오케스트레이터 — 팬아웃)
**독립적인** 조사들을 병렬로 실행해 그 보고서를 하나의 에이전트가 합칠 수 있을 때만 고릅니다.

- `/ship` → `code-reviewer` + `security-auditor` + `test-engineer`에게 병렬로 팬아웃한 뒤, 보고서를 종합해 진행/중단(go/no-go) 결정을 내립니다

이 저장소가 권장하는 오케스트레이션 패턴은 이것뿐입니다. 전체 패턴 목록과 안티패턴은 [references/orchestration-patterns.md](../references/orchestration-patterns.md)를 보세요.

## 결정 매트릭스

```
Is the work a single perspective on a single artifact?
├── Yes → Direct persona invocation
└── No  → Are the sub-tasks independent (no shared mutable state, no ordering)?
         ├── Yes → Slash command with parallel fan-out (e.g. /ship)
         └── No  → Sequential slash commands run by the user (/spec → /plan → /build → /test → /review)
```

## 실전 예시: 올바른 오케스트레이션

`/ship`은 이 저장소의 대표적인 팬아웃 오케스트레이터입니다.

```
/ship
  ├── (parallel) code-reviewer    → review report
  ├── (parallel) security-auditor → audit report
  └── (parallel) test-engineer    → coverage report
                  ↓
        merge phase (main agent)
                  ↓
        go/no-go decision + rollback plan
```

잘 동작하는 이유는 다음과 같습니다.
- 각 보조 에이전트는 같은 diff를 다루지만 **서로 다른 관점**의 결과를 냅니다
- 서로 의존하지 않으므로 진짜 병렬 처리가 되고 실제 소요 시간이 줄어듭니다
- 각각 새 컨텍스트 창에서 실행되므로 메인 세션이 어수선해지지 않습니다
- 합치는 단계는 작고 전체 컨텍스트가 있을 때 이득이 크므로 메인 에이전트에 둡니다

## 실전 예시: 잘못된 오케스트레이션(만들지 마세요)

"어떤 다른 페르소나를 호출할지 결정하는" 일을 하는 `meta-orchestrator` 페르소나입니다.

```
/work-on-pr → meta-orchestrator
                  ↓ (decides "this needs a review")
              code-reviewer
                  ↓ (returns)
              meta-orchestrator (paraphrases result)
                  ↓
              user
```

실패하는 이유는 다음과 같습니다.
- 도메인 가치가 없는 순수한 라우팅 층입니다
- 바꿔 말하는 단계가 두 번 늘어 정보 손실이 생기고 토큰 비용이 2배가 됩니다
- 사용자는 이미 검토를 원한다는 것을 알고 있으니 `/review`를 직접 호출하게 두면 됩니다
- 슬래시 명령과 `AGENTS.md`의 의도 매핑이 이미 하는 일을 되풀이합니다

## 페르소나 규칙

1. 페르소나는 하나의 역할과 하나의 출력 형식을 가집니다. 두 번째 역할을 넣고 싶어진다면 두 번째 페르소나를 만드세요.
2. **페르소나는 다른 페르소나를 호출하지 않습니다.** 조합은 슬래시 명령이나 사용자의 일입니다. Claude Code에서는 이것이 플랫폼의 강제 제약이기도 합니다. *"subagents cannot spawn other subagents"* 이므로 규칙이 자동으로 지켜집니다.
3. 페르소나는 스킬(*어떻게*)을 호출할 수 있습니다.
4. 모든 페르소나 파일은 어디에 들어맞는지를 밝히는 "Composition" 블록으로 끝납니다.

## Claude Code 연동

이 저장소의 페르소나는 수정 없이 Claude Code 보조 에이전트와 Agent Teams 팀원으로 쓰도록 설계되었습니다.

- **보조 에이전트로:** 이 플러그인을 활성화하면 자동으로 발견됩니다(경로 설정 불필요). Agent 도구를 `subagent_type: code-reviewer`(또는 `security-auditor`, `test-engineer`)로 사용합니다. `/ship`이 대표적인 예입니다.
- **Agent Teams 팀원으로**(실험적, `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` 필요): 팀원을 만들 때 같은 페르소나 이름을 참조합니다. 페르소나 본문은 팀원의 시스템 프롬프트를 대체하지 않고 추가 지시로 **덧붙여집니다**. 따라서 페르소나 텍스트는 리더가 설치하는 팀 조율 지시(SendMessage, 작업 목록 도구 등) 위에 놓입니다.

보조 에이전트는 결과를 메인 에이전트에게 보고하기만 합니다. Agent Teams에서는 팀원끼리 직접 메시지를 주고받을 수 있습니다. 보고서로 충분하면 보조 에이전트를 쓰고, 보조 에이전트들이 서로의 발견을 반박해야 할 때(예: 경쟁 가설 디버깅)는 Agent Teams를 쓰세요. 전체 매핑은 [references/orchestration-patterns.md](../references/orchestration-patterns.md)를 보세요.

플러그인 에이전트는 `hooks`, `mcpServers`, `permissionMode` 머리말을 지원하지 않습니다. 이 필드들은 조용히 무시됩니다. 여기서 새 페르소나를 쓸 때는 이 필드에 기대지 마세요.

## 새 페르소나 추가하기

1. 기존 페르소나와 같은 머리말 형식으로 `agents/<role>.md`를 만듭니다.
2. 역할, 범위, 출력 형식, 규칙을 정의합니다.
3. 맨 아래에 **Composition** 블록(Invoke directly when / Invoke via / Do not invoke from another persona)을 추가합니다.
4. 이 파일 맨 위의 표에 페르소나를 추가합니다.
5. 페르소나가 새 오케스트레이션 패턴을 가능하게 한다면, 그 패턴을 페르소나 파일에 직접 만들어 내지 말고 `references/orchestration-patterns.md`에 문서화합니다.
