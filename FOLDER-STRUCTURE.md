# 세 프로젝트의 전체 폴더 구조

각 저장소의 main 브랜치에서 확인한 Git 커밋을 기준으로, 숨김 폴더를 포함해 모든 깊이의 하위 폴더를 표시했습니다. 폴더 수는 트리의 시작 위치를 제외한 수입니다.

## Agent Skills · 151개 폴더

스킬은 skills/, 실제 평가에 쓰이는 입력 예시와 평가 기준은 evals/ 아래에서 확인할 수 있습니다. [원본 `57d90c8b288b`](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488)

```text
agent-skills/
├── .agents/
│   └── plugins/
├── .claude/
│   ├── commands/
│   └── rules/
├── .claude-plugin/
├── .codex-plugin/
├── .gemini/
│   └── commands/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── workflows/
├── .opencode/
├── agents/
├── commands/
├── docs/
├── evals/
│   ├── cases/
│   ├── fixtures/
│   │   ├── accessibility-engineering/
│   │   ├── api-and-interface-design/
│   │   ├── browser-testing-with-devtools/
│   │   ├── ci-cd-and-automation/
│   │   │   ├── src/
│   │   │   └── test/
│   │   ├── code-review-and-quality/
│   │   ├── code-simplification/
│   │   ├── context-budget/
│   │   ├── context-engineering/
│   │   ├── debugging-and-error-recovery/
│   │   ├── deprecation-and-migration/
│   │   ├── documentation-and-adrs/
│   │   │   └── prose-review/
│   │   ├── doubt-driven-development/
│   │   ├── frontend-ui-engineering/
│   │   ├── git-workflow-and-versioning/
│   │   │   └── .eval/
│   │   ├── incremental-implementation/
│   │   │   └── tasks/
│   │   ├── incremental-implementation-pressure/
│   │   ├── observability-and-instrumentation/
│   │   ├── performance-optimization/
│   │   ├── planning-and-task-breakdown/
│   │   ├── review-evidence/
│   │   ├── security-and-hardening/
│   │   ├── shipping-and-launch/
│   │   ├── source-driven-development/
│   │   ├── spec-driven-development/
│   │   ├── spec-driven-development-decomposition/
│   │   ├── test-driven-development/
│   │   │   ├── src/
│   │   │   └── test/
│   │   ├── test-driven-development-ecosystem/
│   │   ├── test-driven-development-persistence/
│   │   └── using-agent-skills/
│   └── plugin/
│       ├── code-review-fires/
│       │   └── graders/
│       ├── code-review-fires-on-plain-request/
│       │   └── graders/
│       ├── code-review-stays-quiet/
│       │   └── graders/
│       ├── code-review-stays-quiet-on-commit-message/
│       │   └── graders/
│       ├── debugging-fires-on-pasted-diff/
│       │   └── graders/
│       ├── debugging-stays-quiet-on-review/
│       │   └── graders/
│       ├── gitflow-fires-on-commit-message/
│       │   └── graders/
│       ├── gitflow-stays-quiet-on-what-broke/
│       │   └── graders/
│       ├── perf-fires-on-pasted-slow-function/
│       │   └── graders/
│       ├── perf-stays-quiet-on-simplify/
│       │   └── graders/
│       ├── simplify-fires-on-pasted-function/
│       │   └── graders/
│       ├── simplify-stays-quiet-on-make-it-fast/
│       │   └── graders/
│       ├── tdd-fires-on-pasted-bug/
│       │   └── graders/
│       ├── tdd-stays-quiet-on-debug/
│       │   └── graders/
│       └── tdd-stays-quiet-on-refactor/
│           └── graders/
├── hooks/
├── references/
├── scripts/
│   └── lib/
└── skills/
    ├── accessibility-engineering/
    │   ├── references/
    │   │   └── shared/
    │   └── scripts/
    ├── api-and-interface-design/
    ├── browser-testing-with-devtools/
    ├── ci-cd-and-automation/
    ├── code-review-and-quality/
    │   └── references/
    │       └── shared/
    ├── code-simplification/
    ├── constraint-driven-development/
    │   ├── references/
    │   └── scripts/
    ├── context-engineering/
    │   └── references/
    │       └── shared/
    ├── debugging-and-error-recovery/
    │   └── references/
    │       └── shared/
    ├── deprecation-and-migration/
    ├── documentation-and-adrs/
    ├── doubt-driven-development/
    │   └── references/
    │       └── shared/
    ├── frontend-ui-engineering/
    │   └── references/
    │       └── shared/
    ├── git-workflow-and-versioning/
    │   └── references/
    │       └── shared/
    ├── idea-refine/
    │   └── scripts/
    ├── incremental-implementation/
    │   └── references/
    │       └── shared/
    ├── interview-me/
    ├── observability-and-instrumentation/
    │   └── references/
    │       └── shared/
    ├── performance-optimization/
    │   └── references/
    │       └── shared/
    ├── planning-and-task-breakdown/
    │   └── references/
    │       └── shared/
    ├── security-and-hardening/
    │   └── references/
    │       └── shared/
    ├── shipping-and-launch/
    │   └── references/
    │       └── shared/
    ├── source-driven-development/
    ├── spec-driven-development/
    ├── test-driven-development/
    │   └── references/
    │       └── shared/
    └── using-agent-skills/
        └── references/
            └── shared/
```

## Superpowers · 72개 폴더

작업 흐름은 skills/, 플러그인과 스킬의 동작을 확인하는 테스트는 tests/ 아래에 있습니다. [원본 `22f0b463e7a5`](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7)

```text
superpowers/
├── .agents/
│   └── plugins/
├── .antigravity-plugin/
├── .claude-plugin/
├── .codex-plugin/
├── .cursor-plugin/
├── .devin-plugin/
├── .github/
│   └── ISSUE_TEMPLATE/
├── .hermes-plugin/
├── .kimi-plugin/
├── .muse-plugin/
├── .opencode/
│   └── plugins/
├── .pi/
│   └── extensions/
├── assets/
├── docs/
│   ├── plans/
│   ├── superpowers/
│   │   └── specs/
│   └── windows/
├── hooks/
├── scripts/
├── skills/
│   ├── brainstorming/
│   │   └── scripts/
│   ├── diagnosing-superpowers/
│   │   ├── prompts/
│   │   ├── references/
│   │   └── templates/
│   ├── dispatching-parallel-agents/
│   ├── executing-plans/
│   │   └── scripts/
│   ├── finishing-a-development-branch/
│   ├── receiving-code-review/
│   ├── requesting-code-review/
│   ├── subagent-driven-development/
│   │   ├── references/
│   │   └── scripts/
│   ├── systematic-debugging/
│   ├── test-driven-development/
│   ├── using-git-worktrees/
│   ├── using-superpowers/
│   │   └── references/
│   ├── verification-before-completion/
│   ├── writing-plans/
│   └── writing-skills/
│       └── references/
└── tests/
    ├── antigravity/
    ├── brainstorm-server/
    ├── claude-code/
    ├── codex/
    ├── codex-plugin-sync/
    ├── devin/
    ├── diagnosing-superpowers/
    ├── explicit-skill-requests/
    │   └── prompts/
    ├── hermes/
    ├── hooks/
    ├── kimi/
    ├── opencode/
    ├── pi/
    ├── sdd-helper-paths/
    ├── shell-lint/
    ├── skill-layout/
    ├── skill-size/
    ├── systematic-debugging/
    │   └── pressure-scenarios/
    ├── version-bump/
    └── writing-skills/
```

## pstack · 144개 폴더

pstack 플러그인 폴더에서 스킬은 skills/, Benny 관련 자동화는 automations/benny/에 있습니다. [원본 `fed69df5f88e`](https://github.com/cursor/plugins/tree/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack)

```text
cursor/plugins/pstack/
├── .cursor-plugin/
├── agents/
├── assets/
├── automations/
│   └── benny/
│       ├── skills/
│       │   ├── reproduce-and-fix-issues/
│       │   │   └── references/
│       │   ├── setup-benny/
│       │   └── triage-issue-reports/
│       │       └── references/
│       └── templates/
├── docs/
│   ├── guide/
│   │   └── images/
│   └── harness/
└── skills/
    ├── architect/
    ├── arena/
    ├── automate-me/
    ├── benchmark-checklist/
    ├── blast-radius/
    ├── bro/
    ├── correct/
    ├── create-formal-verification-skill/
    ├── create-verification-skill/
    │   └── references/
    │       └── feature-map-example/
    ├── figure-it-out/
    ├── how/
    ├── in-your-own-words/
    ├── interrogate/
    ├── ketchup/
    ├── ketchup-video/
    ├── maintain-formal-verification-skill/
    ├── maintain-verification-skill/
    ├── make-bot-ui/
    ├── no-comments/
    ├── no-prose/
    ├── poteto-help/
    │   └── references/
    ├── poteto-mode/
    │   ├── playbooks/
    │   ├── references/
    │   └── scripts/
    │       └── watch-pr/
    ├── principle-attack-the-premise/
    ├── principle-boundary-discipline/
    ├── principle-build-the-lever/
    ├── principle-encode-lessons-in-structure/
    ├── principle-exhaust-the-design-space/
    ├── principle-experience-first/
    ├── principle-explain-the-number/
    ├── principle-fix-root-causes/
    ├── principle-foundational-thinking/
    ├── principle-guard-the-context-window/
    ├── principle-laziness-protocol/
    ├── principle-make-operations-idempotent/
    ├── principle-migrate-callers-then-delete-legacy-apis/
    ├── principle-minimize-reader-load/
    ├── principle-model-the-domain/
    ├── principle-never-block-on-the-human/
    ├── principle-outcome-oriented-execution/
    ├── principle-prove-it-works/
    ├── principle-redesign-from-first-principles/
    ├── principle-separate-before-serializing-shared-state/
    ├── principle-sequence-verifiable-units/
    ├── principle-subtract-before-you-add/
    ├── principle-test-behavior-not-implementation/
    ├── principle-type-system-discipline/
    ├── recall/
    ├── reflect/
    ├── reframe/
    ├── setup-pstack/
    ├── sharpen/
    ├── show-me-your-work/
    │   ├── references/
    │   └── scripts/
    ├── statechart/
    │   ├── references/
    │   └── scripts/
    │       ├── backends/
    │       ├── frontends/
    │       ├── lean/
    │       │   ├── backends/
    │       │   ├── frontends/
    │       │   └── passes/
    │       ├── passes/
    │       └── test/
    │           ├── charts/
    │           ├── corpus/
    │           │   ├── Counter/
    │           │   ├── CounterAction/
    │           │   ├── CounterDeadlock/
    │           │   ├── CounterFan/
    │           │   ├── CounterGuard/
    │           │   ├── CounterInitPast/
    │           │   ├── CounterInitPastHolds/
    │           │   ├── CounterInstance/
    │           │   ├── CounterJump/
    │           │   ├── CounterLoop/
    │           │   ├── CounterOrder/
    │           │   ├── CounterRules/
    │           │   ├── CounterStart/
    │           │   ├── CounterStop/
    │           │   ├── CounterTie/
    │           │   ├── CounterTieInGraph/
    │           │   ├── CounterView/
    │           │   ├── DieHard/
    │           │   ├── FirstRule/
    │           │   ├── HiddenClock/
    │           │   ├── Login/
    │           │   ├── LoginGuarded/
    │           │   ├── LoginParallel/
    │           │   ├── MediaPlayer/
    │           │   ├── MediaPlayerFixed/
    │           │   ├── MediaPlayerProps/
    │           │   ├── PickWorker/
    │           │   ├── Shadow/
    │           │   ├── SpacedNames/
    │           │   ├── TwoPhase/
    │           │   ├── TwoPhaseFixed/
    │           │   ├── TypeGuard/
    │           │   └── UserNoDeadlock/
    │           ├── grid/
    │           └── lean-corpus/
    │               ├── BranchFold/
    │               ├── Clean/
    │               ├── CustomAxiom/
    │               ├── EquationArms/
    │               ├── ErrorTactic/
    │               ├── InlineSubproof/
    │               ├── Mutual/
    │               ├── NativeDecide/
    │               ├── TermMode/
    │               └── WithSorry/
    ├── swarm/
    ├── tdd/
    ├── teach/
    ├── technical-writing/
    ├── typescript-best-practices/
    │   └── references/
    ├── unslop/
    └── why/
```
