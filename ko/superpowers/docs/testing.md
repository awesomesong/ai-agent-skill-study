# Superpowers 테스트하기

Superpowers에는 서로 다른 두 종류의 테스트가 있으며, 각각 자기 디렉터리에 있습니다.

- **`tests/`** — 플러그인의 비LLM 코드가 동작하는가? brainstorm-server JS, OpenCode 플러그인 로딩, codex-plugin 동기화, 분석 유틸리티를 위한 Bash + node + python 통합 테스트입니다.
- **`evals/`** — 에이전트가 실제 LLM 세션에서 올바르게 행동하는가? Claude Code / Codex / Gemini CLI의 실제 tmux 세션을 구동하는 Python 하네스이며, LLM 액터와 검증자가 스킬 준수 여부를 판정합니다.

## 플러그인 테스트

`tests/`에 있습니다. 현재 구성은 다음과 같습니다.

- `tests/brainstorm-server/` — brainstorm 서버 JS 코드를 위한 node 테스트 스위트.
- `tests/opencode/` — OpenCode 플러그인 로딩, 부트스트랩 캐싱, 도구 등록을 위한 bash 테스트.
- `tests/codex-plugin-sync/` — bash 동기화 검증.
- `tests/kimi/` — Kimi 플러그인 매니페스트 연결을 위한 bash/Python 점검.
- `tests/claude-code/test-helpers.sh`, `analyze-token-usage.py` — 남아 있는 bash 테스트가 쓰는 유틸리티.
- `tests/claude-code/test-subagent-driven-development.sh` — 에이전트가 SDD를 설명할 수 있는지 보는 테스트(quorum에 대응하는 것이 없음. 행동이 아니라 설명 회상을 테스트합니다).
- `tests/claude-code/test-subagent-driven-development-integration.sh` — 토큰 분석을 포함한 확장 SDD 통합 테스트(quorum은 YAGNI 부분집합을 다루고, bash는 커밋 수, Claude Code 작업 추적, 토큰 텔레메트리 단언을 더합니다).
- `tests/claude-code/test-worktree-native-preference.sh` — 워크트리 스킬을 위한 RED-GREEN-REFACTOR 검증(quorum은 PRESSURE 단계를 다루고, bash는 RED/GREEN 기준선도 다룹니다).
- `tests/explicit-skill-requests/` — quorum이 다루지 않는 Haiku 전용, 다중 턴, 스킬 이름을 지정한 프롬프트 테스트.
- `tests/diagnosing-superpowers/test-skill-structure.sh` — diagnosing-superpowers 스킬의 구조 점검(머리말, 참조 파일, 누출 검사, 단어 예산). 행동 시나리오 eval 기록은 유지관리자가 저장소 밖에 보관합니다.

플러그인 테스트는 해당 디렉터리의 `run-*.sh` 또는 `npm test`로 실행합니다.

## 스킬 행동 eval

`evals/`에 있습니다([superpowers-evals](https://github.com/prime-radiant-inc/superpowers-evals/) eval 연구소이며, Drill에서 이름이 바뀌었습니다). Quorum은 시스템의 한 부분인 하네스 CLI입니다. Gauntlet QA 에이전트를 통해 실제 코딩 에이전트 CLI를 구동하고, 각 시나리오의 인수 기준과 결정적 사후 점검에 따라 채점합니다. 시나리오는 `evals/scenarios/<name>/`에 있습니다. 설정, 컨테이너 런타임, 안전 모델은 `evals/README.md`를 참고하세요. 빠른 시작(로컬 비상용 실행):

```bash
cd evals
bun install
export SUPERPOWERS_ROOT=/path/to/superpowers
bun run quorum run scenarios/triggering-test-driven-development --coding-agent claude
bun run quorum show <run-dir>
```

Quorum 시나리오는 느리고(각각 3~30분 이상) 실제 LLM 세션을 허용 범위가 넓은 모드로 실행하므로, 먼저 `evals/README.md`의 Live Eval Risk 절을 읽으세요. 공개 CI에서 안전한 것은 정적 게이트(`bun run check`, `bun run quorum check`)뿐이며, 자연스러운 후속 조치는 여전히 계층형 모델(PR에서는 정적 게이트, 야간 및 필요 시 실시간 전수 실행)입니다.
