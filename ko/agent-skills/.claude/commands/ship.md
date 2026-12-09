---
description: 전문가 페르소나들에게 병렬로 팬아웃해 출시 전 체크리스트를 실행한 뒤, 가·부(go/no-go) 결정으로 종합합니다
disable-model-invocation: true
---

agent-skills:shipping-and-launch 스킬을 호출합니다.

`/ship`은 **팬아웃 오케스트레이터**입니다. 현재 변경에 대해 전문가 페르소나 세 개를 병렬로 실행한 뒤, 보고서를 롤백 계획이 있는 하나의 가·부 결정으로 병합합니다. 페르소나들은 공유 상태도 순서도 없이 독립적으로 동작하며, 그래서 여기서 병렬 실행이 안전하고 유용합니다.

## A단계 — 병렬 팬아웃

Agent 도구로 보조 에이전트 세 개를 동시에 띄웁니다. **세 Agent 도구 호출을 한 어시스턴트 턴에 모두 발행해서 병렬로 실행되게 합니다.** 순차 호출은 이 명령의 목적을 무너뜨립니다.

Claude Code에서는 각 호출이 페르소나의 `name` 필드와 일치하는 `subagent_type`을 전달합니다.

1. **`code-reviewer`** — 스테이징된 변경이나 최근 커밋에 대해 5축(정확성, 가독성, 아키텍처, 보안, 성능) 검토를 실행합니다. 표준 검토 템플릿으로 출력합니다.
2. **`security-auditor`** — 취약점 및 위협 모델 점검을 실행합니다. OWASP Top 10, 시크릿 처리, 인증/인가, 의존성 CVE를 확인합니다. 표준 감사 보고서로 출력합니다.
3. **`test-engineer`** — 변경에 대한 테스트 커버리지를 분석합니다. 정상 경로, 엣지 케이스, 오류 경로, 동시성 시나리오의 공백을 찾습니다. 표준 커버리지 분석으로 출력합니다.

Agent 도구가 없는 다른 하네스에서는 각 페르소나의 시스템 프롬프트를 순차적으로 호출하고, 그 출력을 병렬로 돌아온 것처럼 취급합니다. 병합 단계는 그대로 동작합니다.

제약(Claude Code의 보조 에이전트 모델에서 비롯됨):
- 보조 에이전트는 다른 보조 에이전트를 띄울 수 없습니다. 한 페르소나가 다른 페르소나에게 위임하게 두지 않습니다.
- 각 보조 에이전트는 자신만의 컨텍스트 창을 갖고, 보고서만 이 메인 세션에 돌려줍니다.
- 보고만 하는 것이 아니라 서로 대화하는 팀원이 필요하다면 Claude Code Agent Teams를 사용하고 이 페르소나들을 팀원 유형으로 참조합니다(`references/orchestration-patterns.md` 참고).

**페르소나 해석.** `.claude/agents/` 또는 `~/.claude/agents/`에 직접 정의한 `code-reviewer`, `security-auditor`, `test-engineer`가 있으면 이 플러그인의 버전보다 우선합니다. `/ship`은 사용자의 커스터마이징을 자동으로 적용합니다. 이는 의도된 동작입니다. 플러그인 보조 에이전트는 Claude Code의 범위 우선순위 표에서 가장 아래에 있으므로, 사용자 수준 정의가 설계상 이깁니다.

## B단계 — 메인 컨텍스트에서 병합

세 보고서가 모두 돌아오면 (하위 페르소나가 아니라) 메인 에이전트가 이를 종합합니다.

1. **코드 품질** — `code-reviewer`의 Critical/Required 발견 사항과 실패한 테스트, 린트, 빌드 출력을 취합합니다. 검토자 사이의 중복을 정리합니다.
2. **보안** — `security-auditor`의 Critical/High 발견 사항을 출시 차단 요소로 승격합니다. `code-reviewer`의 보안 축과 교차 참조합니다.
3. **성능** — `code-reviewer`의 성능 축에서 가져오고, 해당하면 Core Web Vitals를 교차 확인합니다.
4. **접근성** — 키보드 탐색, 스크린 리더 지원, 대비를 확인합니다(세 페르소나가 다루지 않으므로 여기서 직접 처리하거나 접근성 체크리스트를 호출합니다).
5. **인프라** — 환경 변수, 마이그레이션, 모니터링, 기능 플래그. 직접 확인합니다.
6. **문서화** — README, ADR, 변경 이력. 직접 확인합니다.

## C단계 — 결정과 롤백

하나의 출력을 만듭니다.

```markdown
## Ship Decision: GO | NO-GO

### Blockers (must fix before ship)
- [Source persona: Critical finding + file:line]

### Recommended fixes (should fix before ship)
- [Source persona: Important finding + file:line]

### Acknowledged risks (shipping anyway)
- [Risk + mitigation]

### Rollback plan
- Trigger conditions: [what signals would prompt rollback]
- Rollback procedure: [exact steps]
- Recovery time objective: [target]

### Specialist reports (full)
- [code-reviewer report]
- [security-auditor report]
- [test-engineer report]
```

## 규칙

1. A단계의 세 페르소나는 병렬로 실행합니다. 절대 순차로 실행하지 않습니다.
2. 페르소나는 서로를 호출하지 않습니다. 메인 에이전트가 B단계에서 병합합니다.
3. GO 결정을 내리기 전에 롤백 계획이 반드시 있어야 합니다.
4. 어떤 페르소나든 Critical 발견 사항을 돌려주면, 사용자가 명시적으로 위험을 수용하지 않는 한 기본 판정은 NO-GO입니다.
5. **다음이 모두 참일 때만 팬아웃을 건너뜁니다.** 변경이 파일 2개 이하이고, diff가 50줄 미만이며, 인증, 결제, 데이터 접근, 설정/환경을 건드리지 않는 경우입니다. 그 밖에는 기본적으로 팬아웃합니다. `/ship`은 프로덕션으로 가는 변경을 위해 설계되었습니다. 영향 범위가 작지 않다면 diff가 작아 보여도 병렬 검토를 실행합니다.
