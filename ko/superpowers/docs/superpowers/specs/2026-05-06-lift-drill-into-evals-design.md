# drill을 superpowers의 `evals/`로 옮기기 — 설계

## 배경

drill은 `obra/drill`이라는 별도 저장소에 있는 Python 스킬 준수 벤치마크입니다. 실제 tmux 세션을 구동하고, LLM 행위자(actor)를 모의 사용자로 돌리고, 결과 대화 기록에 LLM 검증자(verifier)를 돌려서 시나리오별 통과/실패를 보고합니다. Claude Code, Codex, Gemini CLI를 지원하며, 최근 커밋에 따르면 OpenCode와 Copilot CLI도 지원합니다.

drill은 이미 superpowers의 *사실상* 평가(eval) 하니스입니다. drill 저장소의 PRI-1397 커밋 시리즈는 superpowers의 bash 테스트 약 22개를 drill 시나리오로 옮겼고, superpowers의 가장 최근 커밋(`a2292c5`)은 중복된 bash 테스트를 *"replaced by drill behavioral coverage"*라는 메시지와 함께 명시적으로 제거했습니다. 이행의 흐름은 이미 있으며, 이 명세가 그것을 마무리합니다.

이 작업은 drill을 superpowers의 `evals/` 아래로 옮기고, drill 시나리오의 커버리지를 파일별로 검증한 뒤 중복된 bash 테스트를 삭제하며, 기여자가 새 구조에 도착하도록 문서를 갱신합니다.

## 목표

1. `evals/`가 superpowers의 정식 평가 하니스가 됩니다. drill 소스 전체, 시나리오, 픽스처, 프롬프트, 백엔드 설정, 테스트를 포함합니다.
2. `superpowers/tests/`의 bash 테스트 중 drill 시나리오가 100% 커버한다고 개별적으로 검증된 것은 삭제하고, 나머지는 보존합니다.
3. `tests/`(플러그인 인프라: bash + node + python 통합 테스트)와 `evals/`(행위자 + 검증자를 쓰는 LLM 동작)의 구분이 의미 있고 문서화되어 있습니다.
4. 최상위 문서(`README.md`, `CLAUDE.md`, `docs/testing.md`)가 기여자를 올바른 곳으로 안내합니다.
5. 독립된 `obra/drill` 저장소는 계속 존재하며(이 PR은 건드리지 않습니다), 이 PR이 병합된 뒤 별도의 수동 단계로 아카이브합니다.

## 비목표

- **CI 통합.** 여기서는 수동 실행만 합니다. 자연스러운 후속 작업은 "계층형"입니다. 모든 PR에서는 빠른 부분 집합을, 야간과 요청 시에는 전체를 돌립니다. 이를 위해서는 API 예산 결정, GitHub Actions 시크릿, `tmux` + `node` + `python` + `claude` / `codex` / `gemini` CLI가 설치된 러너 이미지가 필요합니다. 이번 범위 밖입니다.
- **스킬과 시나리오의 같은 위치 배치.** 시나리오는 `evals/scenarios/`에 중앙 집중으로 둡니다. 나중에 각 스킬이 자기 시나리오를 소유하기로 정한다면 경로를 찾아 바꾸는 작업일 뿐이며, YAML 형식은 바뀌지 않습니다.
- **내부 Python 패키지 이름 변경**(`drill` → `evals`). 디렉터리는 `evals/`(사용자에게 보이는 쪽)로 하고, Python 패키지는 diff를 작게 유지하려고 `drill`이라는 이름을 그대로 둡니다. `evals/README.md`에 짧은 메모로 설명합니다.
- **drill 저장소 아카이브.** 이 PR은 `obra/drill`을 건드리지 않습니다. 병합 후 drill 저장소는 수동으로 아카이브합니다(GitHub에서 읽기 전용, README에 `obra/superpowers/evals/`를 가리키는 안내).
- **`tests/claude-code/analyze-token-usage.py`를 `evals/bin/`으로 옮기기.** 유용한 유틸리티이지만 테스트 코드는 아닙니다. 나중에 옮길 수 있으며, 이 PR에서 필수는 아닙니다.

## 브랜치

`dev`에서 `f/evals-lift`로 브랜치를 땁니다. 이 작업은 열려 있는 `f/cross-platform` PR과 독립적입니다. 겹치는 파일 변경은 `README.md` 정도일 수 있는데, 충돌하더라도 병합 시점에 풀 수 있을 만큼 작습니다.

## 이전 후의 아키텍처

```
superpowers/
  evals/                              ← 신규 (drill 전체 복사)
    pyproject.toml                    (Python 3.11, uv로 관리)
    uv.lock
    .gitignore                        (drill 자체 것; results/, .venv/, .env)
    README.md                         (drill의 README였음; 설치 안내 갱신)
    CLAUDE.md                         (drill의 CLAUDE.md였음; 경로 갱신)
    docs/
      design.md                       (drill의 설계 — 그대로 보존, 이 명세에서 상호 링크)
      manual-testing.md
      pressure-and-red-testing.md
    drill/                            (Python 패키지; 이름 유지; cli, engine, actor, verifier 등)
    backends/                         (claude-*.yaml, codex.yaml, gemini.yaml)
    scenarios/                        (YAML 시나리오 32개 이상)
    setup_helpers/                    (Python 헬퍼 15개; create_base_repo, sdd_*, spec_*, worktree 등)
    fixtures/                         (template-repo, sdd-go-fractals, sdd-svelte-todo)
    prompts/                          (actor.md, verifier.md)
    bin/                              (단언 헬퍼 스크립트: tool-called, tool-count 등)
    tests/                            (drill 자체의 pytest 모음)

  tests/                              ← bash 테스트는 기본적으로 보존
    brainstorm-server/                ← 유지 (brainstorm-server JS 코드용 node 테스트)
    opencode/                         ← 유지 (플러그인 로딩 테스트)
    codex-plugin-sync/                ← 유지 (동기화 검증)
    claude-code/                      ← 대부분 유지 — 삭제 관문 참고
    explicit-skill-requests/          ← 대체가 검증되지 않으면 유지
    skill-triggering/                 ← 대체가 검증되지 않으면 유지
    subagent-driven-dev/              ← 대체가 검증되지 않으면 유지

  docs/
    testing.md                        ← 갱신 ("플러그인 테스트" + "스킬 동작 평가"로 분리)
    superpowers/
      specs/
        2026-05-06-lift-drill-into-evals-design.md   ← 이 명세

  README.md                           ← Contributing 섹션에 evals/를 가리키는 짧은 안내
  CLAUDE.md                           ← "평가 하니스는 evals/에 있음" 한 줄 안내
```

이 PR 이후 `tests/`와 `evals/` 디렉터리는 뚜렷이 다른 역할을 맡습니다.

- **`tests/`** — 플러그인의 비 LLM 코드가 동작하는가? brainstorm-server JS 코드, OpenCode 플러그인 로딩, codex-plugin-sync 동기화 검증에 대한 단위·통합 테스트입니다. Bash + node + python.
- **`evals/`** — 에이전트가 실제 LLM 세션에서 올바르게 행동하는가? 행위자 + 검증자를 쓰는 drill 시나리오입니다. Python 전용이며 실제 tmux 세션을 돌립니다.

## 삭제 관문(bash 테스트별)

bash 테스트는 drill 시나리오가 그 테스트의 모든 단언을 검증 가능하게 커버할 *때만* 삭제합니다. 구현 계획은 이 검증을 파일별로 문서화합니다. bash 테스트를 읽고, 검사 항목을 나열하고, drill 시나리오를 찾아, 각 검사 항목에 대응하는 `verify.assertions` 또는 `verify.criteria` 항목이 있는지 확인합니다. 하나라도 빠졌다면 drill 시나리오를 확장하거나 bash 테스트를 유지하는 선택지가 있습니다. 기본값은 유지입니다.

**잠정 커버리지 맵**(커밋 메시지 기반이며, 삭제 전에 파일별 검증이 필요합니다):

| bash 테스트 | 대체한다고 주장되는 drill | 커버리지 상태 |
|-----------|---------------------------|-----------------|
| `tests/skill-triggering/prompts/*` (프롬프트 파일 6개) | `triggering-*.yaml` (시나리오 6개) | 후보 — 삭제 전에 프롬프트별로 검증 |
| `tests/skill-triggering/run-test.sh`, `run-all.sh` | 해당 없음 (테스트가 아니라 실행기) | **유지** — 실행기 스크립트 |
| `tests/explicit-skill-requests/prompts/please-use-brainstorming.txt` | 검증 필요 — drill에 뚜렷이 대응하는 것이 아직 없음 | drill 시나리오를 추가하지 않으면 **유지**할 가능성이 높음 |
| `tests/explicit-skill-requests/prompts/use-systematic-debugging.txt` | 검증 필요 — drill에 뚜렷이 대응하는 것이 없음 | drill 시나리오를 추가하지 않으면 **유지**할 가능성이 높음 |
| `tests/explicit-skill-requests/run-claude-describes-sdd.sh` | 부분적으로 → `mid-conversation-skill-invocation.yaml` | 후보 — 스크립트별로 검증 |
| `tests/explicit-skill-requests/run-haiku-test.sh` | Haiku 고유 동작을 커버하는 drill 시나리오 없음 | **유지** |
| `tests/explicit-skill-requests/run-multiturn-test.sh`, `run-extended-multiturn-test.sh` | 다중 턴 누적을 커버하는 drill 시나리오 없음 | drill 시나리오를 추가하지 않으면 **유지** |
| `tests/explicit-skill-requests/run-test.sh`, `run-all.sh` | 해당 없음 (실행기) | **유지** |
| `tests/subagent-driven-dev/go-fractals/`, `tests/subagent-driven-dev/svelte-todo/` | `sdd-go-fractals.yaml`, `sdd-svelte-todo.yaml` | 후보 — 삭제 전에 검증 (테스트 모음 통과에 대한 실제 단언이 들어 있음) |
| `tests/claude-code/test-document-review-system.sh` | `spec-reviewer-catches-planted-flaws.yaml` | 후보 — 삭제 전에 검증 |
| `tests/claude-code/test-requesting-code-review.sh` | `code-review-catches-planted-bugs.yaml` | 후보 — 삭제 전에 검증 |
| `tests/claude-code/test-subagent-driven-development-integration.sh` | `sdd-rejects-extra-features.yaml` (YAGNI 부분 집합) | **부분적** — bash 테스트는 커밋 3개 이상 / `npm test` 통과 / `analyze-token-usage.py` 실행도 단언합니다. drill 시나리오는 금지된 export + 관문 역할의 검토자를 단언합니다. 대부분 겹치지 않으므로 거의 확실히 **유지 + drill 시나리오 확장**입니다. |
| `tests/claude-code/test-subagent-driven-development.sh` | 메타/문서 테스트(에이전트에게 SDD를 *설명*하게 함). 설명 테스트를 커버하는 drill 시나리오는 없음 | drill 시나리오를 추가하지 않으면 **유지** |
| `tests/claude-code/test-worktree-native-preference.sh` | `worktree-creation-under-pressure.yaml` | 후보 — 삭제 전에 검증 |
| `tests/claude-code/test-helpers.sh`, `run-skill-tests.sh`, `analyze-token-usage.py` | 해당 없음 (테스트가 아니라 유틸리티) | **유지** — 라이브러리/도구 |

## 검증 프로토콜(보조 에이전트가 관문 역할)

구현 계획의 모든 변경은 커밋 전에 독립된 보조 에이전트가 교차 확인합니다.

| 변경 범주 | 보조 에이전트 검증 |
|----------------|----------------------|
| bash 테스트 삭제마다 | 다음을 담아 보조 에이전트를 디스패치합니다. (a) bash 테스트 파일 내용, (b) 후보 drill 시나리오 YAML, (c) 프롬프트: *"List every assertion the bash test makes. List every verify entry in the drill scenario. For each bash assertion, find a matching drill check or report it as unmatched. Output a per-assertion table."* 보조 에이전트의 출력이 관문입니다. 모든 bash 단언에 대응이 있을 때만 삭제합니다. |
| 최초 `evals/` 복사 | 보조 에이전트가 다음을 검증합니다. (a) 출처를 감사할 수 있도록 복사하는 drill SHA가 이전 커밋 메시지에 기록되어 있는지, (b) 모든 파일에서 **파일별 SHA-256 체크섬**이 drill 저장소와 일치하는지(파일 개수만이 아니라), (c) 제외 경로(`.git/`, `.venv/`, `results/`, `.env`, `__pycache__/`, `*.egg-info/`, 모든 `.private-journal/`)가 `evals/`에 없는지, (d) 모든 백엔드 YAML이 이전 후에도 존재하는 경로를 참조하는지, (e) `pyproject.toml`, `uv.lock`, `.gitignore`가 온전한지. |
| drill 자체의 pytest 모음 | 보조 에이전트가 경로 기본값을 바꾼 뒤 `cd evals && uv run pytest`를 실행합니다. drill은 `evals/tests/`에 자체 pytest 모음을 갖추고 있으며, 여기에는 `SUPERPOWERS_ROOT` 환경 변수 동작을 검사하는 `test_backend.py`가 있습니다. 이 테스트들은 헬퍼에 맞게 수정되어 계속 통과해야 합니다. |
| 삭제 후 참조 정리 | 보조 에이전트가 superpowers 트리 전체(`node_modules/`, `.venv/`, `evals/` 제외)에서 삭제된 bash 테스트 경로에 대한 참조를 grep합니다. 검색 대상: `docs/`, `docs/superpowers/plans/`, `RELEASE-NOTES.md`, `CLAUDE.md`, `GEMINI.md`, `AGENTS.md`, `README.md`, `.github/`, `scripts/`, `.opencode/INSTALL.md`, `.codex-plugin/INSTALL.md`, `lefthook.yml`. 걸리는 항목은 갱신하거나 놓친 의존성을 드러냅니다. |
| 경로 기본값 변경(`SUPERPOWERS_ROOT` 기본값) | 보조 에이전트가 경로 변경 후 저렴한 drill 시나리오를 하나 이상(예: `triggering-test-driven-development`) 실행해 여전히 통과하는지 확인합니다. 코드 검토만이 아니라 실제 검증입니다. |
| PR 직전 최종 적대적 검토 | 보조 에이전트 두 개를 병렬로 돌리되, "가장 정당한 문제를 가장 많이 찾는 쪽에 5점"이라는 틀을 씁니다. cross-platform PR에서 쓴 것과 같은 프로토콜입니다. 소스 코드와 동작을 모두 검증합니다. |

보조 에이전트 작업마다 구현 계획에 입력과 통과 기준을 명시한 별도 항목을 둡니다. 보조 에이전트의 출력은 해당 커밋 메시지("Subagent verification: …")에 요약해, 과정을 감사할 수 있게 합니다.

## 구체적인 경로/설정 수정

**이 명세를 쓰기 전에 검증했습니다.** `drill/cli.py`는 `PROJECT_ROOT = Path(__file__).parent.parent`를 정의합니다. 이전 후에는 `cli.py`가 `evals/drill/cli.py`에 있으므로 `PROJECT_ROOT`는 `evals/`로, `PROJECT_ROOT.parent`는 superpowers 저장소 루트로 해석됩니다. 이 값이 `SUPERPOWERS_ROOT`의 기본값이 되어야 합니다.

**YAML 치환 감사.** `claude*.yaml` 백엔드 설정 네 개만 `${SUPERPOWERS_ROOT}`를 `args`(`--plugin-dir` 플래그용)에 보간합니다. `codex.yaml`과 `gemini.yaml`은 `required_env`에 `SUPERPOWERS_ROOT`를 나열할 뿐이며, 이는 실행 전/후 훅에서 `engine.py:233` / `setup.py:25`의 `os.environ["SUPERPOWERS_ROOT"]` 조회가 소비합니다. 헬퍼가 `os.environ`을 변경하면 두 코드 경로를 모두 다룹니다.

| 파일 | 현재 | 이후 |
|------|---------|-------|
| `drill/cli.py` | 모듈 임포트 시 `load_dotenv(PROJECT_ROOT / ".env")`; `SUPERPOWERS_ROOT`에 대한 언급 없음 | `load_dotenv` 뒤에 새 헬퍼 `_set_superpowers_root_default()`를 호출해, 아직 설정되지 않은 경우에만 `os.environ["SUPERPOWERS_ROOT"]`를 `str(PROJECT_ROOT.parent)`로 설정합니다. 순서: `load_dotenv` → 기본값 설정 → click 그룹 정의. |
| `drill/engine.py:233`, `drill/setup.py:25` | `os.environ["SUPERPOWERS_ROOT"]`에 직접 접근(설정되지 않았으면 KeyError) | 변경 없음. CLI 시작 훅이 엔진/setup이 실행될 때 환경 변수가 설정되어 있음을 보장합니다. |
| `backends/claude*.yaml` (5개 파일) | `--plugin-dir`용 `args`에 `${SUPERPOWERS_ROOT}`가 치환됨 | 변경 없음. YAML 치환은 백엔드 로드 시점에 `os.environ`을 읽는데, 이는 CLI 시작 이후입니다. |
| `backends/codex.yaml`, `backends/gemini.yaml` | `required_env`에만 `SUPERPOWERS_ROOT`가 있음 | `required_env`에서 제거합니다(헬퍼가 제공). `claude*.yaml`은 하위 호환을 위해 `required_env`를 유지합니다(환경 변수가 덮어쓰기로 동작). |
| `evals/tests/test_backend.py` | `SUPERPOWERS_ROOT`가 `required_env` 목록에 있다고 단언하는 테스트와 경로 해석 테스트 | 새 계약에 맞게 테스트를 수정합니다. 헬퍼가 제공하는 기본값, 환경 변수 덮어쓰기는 여전히 동작, codex/gemini는 더 이상 `required_env`가 필요하지 않음. |
| `evals/README.md` | "export SUPERPOWERS_ROOT=/path/to/superpowers" | export 줄을 삭제하고, 환경 변수가 `evals/`의 부모 디렉터리로 자동 기본 설정된다고 적습니다. 유일하게 필요한 설정은 `ANTHROPIC_API_KEY`(또는 `OPENAI_API_KEY` / Gemini 인증)라고 언급합니다. |
| `evals/CLAUDE.md` | 같음 | 같음 |
| `evals/.gitignore` | drill의 기존 패턴(`results/`, `.venv/`, `__pycache__/`, `.env`, `*.pyc`, `*.egg-info/`, `dist/`, `build/`, `.claude/`) | 그대로 복사합니다. 패턴은 파일 위치를 기준으로 하므로 `evals/` 아래에서도 올바르게 적용됩니다. |
| `evals/lefthook.yml` | drill은 `pre-commit: uv run ruff check && uv run ty check`를 정의한 `lefthook.yml`을 포함 | `evals/lefthook.yml`로 옮깁니다. (a) superpowers 루트에 lefthook을 설치하고 `evals/lefthook.yml`로 연동하거나, (b) 기여자가 `cd evals && lefthook run pre-commit`을 수동으로 실행하도록 문서화합니다. **구현에서의 결정: 단순함을 위해 (b)** — superpowers의 최상위 워크플로는 바뀌지 않습니다. |

`.env` 위치: `evals/.env`를 유지합니다(gitignore 대상). 기여자는 여기서 값을 불러오거나 셸 환경에 `ANTHROPIC_API_KEY`를 설정합니다.

**소폭 추가가 필요한 superpowers 최상위 파일:**

- `superpowers/.gitignore`: `evals/results/`, `evals/.venv/`, `evals/.env`를 추가합니다(이중 안전장치. `evals/.gitignore`가 이미 로컬에서 이를 다룹니다).
- `superpowers/CLAUDE.md`: 에이전트가 찾을 수 있도록 "Eval harness lives at `evals/` — see `evals/README.md`" 한 줄 안내를 추가합니다.
- `superpowers/docs/testing.md`: "## Plugin tests"(기존 tests/ 내용에서 삭제된 테스트 참조를 정리한 것)와 "## Skill behavior evals"(한 문단 요약 + `evals/`를 가리키는 안내)로 나눕니다.
- `superpowers/README.md`: Contributing 섹션에 스킬 동작 테스트는 `evals/`를 보라는 한 줄을 추가합니다.

## 이전 순서

각 단계는 별도의 커밋(또는 작은 커밋 묶음)입니다. 2단계가 가장 큰 단일 커밋(drill 그대로 복사)이고, 이후 단계는 작고 원자적입니다.

```
1. `dev`에서 브랜치를 땁니다 (f/evals-lift)

2. drill 저장소를 evals/로 복사 (단일 커밋, 되돌리기 쉬움)
   ├─ 복사 시점의 drill SHA를 기록 → 커밋 메시지
   ├─ `rsync -a --exclude=.git --exclude=.venv --exclude=results
   │  --exclude=.env --exclude=__pycache__ --exclude='*.egg-info'
   │  --exclude=.private-journal /path/to/drill/ evals/` 사용
   │  (제외를 명시하기 위해 `cp -r` 대신 rsync 선택; `find evals -name '.git' -type d`가
   │  아무것도 반환하지 않는지로 확인)
   ├─ 보조 에이전트 관문: 제외되지 않은 모든 파일에서 파일별 SHA-256 체크섬이
   │  drill 저장소와 일치; 제외 경로가 evals/에 없음
   └─ 스모크 확인: `cd evals && uv sync` 성공 (설치만 증명하며,
      동작 테스트는 아님)

3. 경로 기본값 갱신
   ├─ drill/cli.py에 _set_superpowers_root_default() 헬퍼 추가
   ├─ load_dotenv 뒤, click 그룹 정의 앞에 연결
   ├─ evals/README.md와 evals/CLAUDE.md 갱신 (SUPERPOWERS_ROOT 설치 단계 삭제)
   ├─ codex.yaml/gemini.yaml의 required_env에서 SUPERPOWERS_ROOT 제거
   │  (claude*.yaml에서는 덮어쓰기용으로 유지)
   └─ 새 계약에 맞게 evals/tests/test_backend.py 갱신

4. 새 위치에서 검증 (확인 두 가지)
   ├─ drill 자체 pytest 실행: `cd evals && uv run pytest` — 통과해야 함
   └─ 저렴한 drill 시나리오 실행: `cd evals && uv run drill run
      triggering-test-driven-development -b claude` — 통과해야 함.
      코드 검토만이 아닌 실제 동작 검증.

5. bash 테스트 삭제 단계 — 파일별, 보조 에이전트 관문
   삭제 후보 목록의 각 파일에 대해:
   a. 보조 에이전트가 bash 테스트 단언과 drill 시나리오의 verify 블록을 비교
   b. 통과 기준: 모든 bash 단언에 대응하는 drill 검사가 있음
   c. 통과하면 → bash 테스트 파일 삭제 (파일당 또는 일관된 묶음당 커밋 하나)
   d. 실패하면 → drill 시나리오를 확장(별도 커밋 + 검증)하거나
      bash 테스트를 유지(커밋 없음)

6. 오래된 참조 정리
   ├─ 보조 에이전트가 superpowers 트리(node_modules/, .venv/,
   │  evals/ 제외)에서 삭제된 파일 경로를 grep
   ├─ 검색 대상: docs/, docs/superpowers/plans/, RELEASE-NOTES.md,
   │  CLAUDE.md, GEMINI.md, AGENTS.md, README.md, .github/, scripts/,
   │  .opencode/INSTALL.md, .codex-plugin/INSTALL.md, lefthook.yml
   ├─ 활성 참조 갱신 (예: docs/testing.md, README.md 설치)
   └─ docs/superpowers/plans/*.md와 RELEASE-NOTES.md의 역사적 참조는
      다시 쓰지 않고 짧은 주석("(test removed; behavior covered by
      drill scenario X)")을 붙여 보존 — 이들은 살아 있는 문서가 아니라
      날짜가 찍힌 산출물이기 때문

7. 최상위 문서
   ├─ docs/testing.md 분리
   ├─ CLAUDE.md 안내
   └─ README.md Contributing 섹션

8. 스모크 확인 재실행 (회귀 관문)
   ├─ `cd evals && uv run pytest`
   └─ `cd evals && uv run drill run triggering-test-driven-development -b claude`

9. 최종 적대적 검토
   └─ 병렬 보조 에이전트 두 개, 전체 diff, "가장 정당한 문제를
      가장 많이 찾는 쪽에 5점" 틀. 푸시 전에 발견 사항을 처리.

10. 브랜치를 푸시하고 dev를 대상으로 PR을 엽니다
    └─ PR 설명에 포함할 것: 복사 시점에 고정한 drill SHA, 아카이브 후속 항목
       ("병합 후: obra/drill을 아카이브하고, obra/superpowers/evals/를 가리키는
       README 안내 추가"), 삭제한 파일별 커버리지 증빙.
```

## 검증(구현 후)

구현 계획은 다음을 보여야 합니다.

- 2단계 이후 제외되지 않은 drill 소스 파일이 모두 `evals/`에 있음(보조 에이전트의 `obra/drill@<recorded-sha>`와의 **파일별 SHA-256 체크섬 비교**).
- 제외 경로(`.git/`, `.venv/`, `results/`, `.env`, `__pycache__/`, `*.egg-info/`, `.private-journal/`)가 `evals/`에 없음.
- 2단계 커밋 메시지에 drill 소스 SHA가 기록되어 있음.
- `SUPERPOWERS_ROOT`를 설정하지 않고도 `cd evals && uv sync`가 성공함.
- `cd evals && uv run pytest`가 통과함(drill 자체의 pytest 모음).
- `cd evals && uv run drill list`가 기록된 SHA 시점의 독립 drill 저장소와 같은 시나리오 개수를 반환함.
- `cd evals && uv run drill run triggering-test-driven-development -b claude`가 통과함(경로 기본값이 끝에서 끝까지 동작함을 증명).
- 삭제된 bash 테스트마다: 모든 단언이 drill 검사에 대응함을 보여 주는 보조 에이전트 검증 표가 커밋 메시지에 있음.
- 삭제된 파일 경로에 대한 grep이 살아 있는 superpowers 문서 전체에서 결과 0건을 반환함(6단계 이후). `docs/superpowers/plans/*.md`와 `RELEASE-NOTES.md`의 역사적 참조는 다시 쓰지 않고 주석을 붙임.
- `docs/testing.md`에 "Plugin tests"와 "Skill behavior evals" 섹션이 모두 있음.
- drill 저장소의 이력은 건드리지 않으며, `obra/drill`은 이 PR의 영향을 받지 않음.
- PR 설명에 병합 후 `obra/drill`을 아카이브해야 한다는 후속 항목이 명시되어 있음.

## 열린 질문

없습니다. 확인이 필요했던 결정은 모두 내렸습니다.

| 질문 | 결정 |
|----------|----------|
| drill은 superpowers의 어디에 두는가? | `evals/`(drill에서 이름 변경); 독립 저장소는 별도 단계로 아카이브 |
| 중복된 bash 테스트의 운명은? | 보조 에이전트가 커버리지를 검증한 뒤 파일별로 삭제; 기본값은 유지 |
| 시나리오 배치는? | `evals/scenarios/`에 중앙 집중 |
| Python 툴체인의 위치는? | `evals/`에 자기 완결적으로 |
| CI 통합은? | 이 PR에서는 수동 실행만; 향후 경로는 문서화 |
| 이전 방식은? | 단순 복사; drill 저장소의 이력은 트리 안이 아니라 아카이브된 저장소에 보존 |
| 내부 Python 패키지 이름은? | `drill`로 유지(디렉터리는 `evals/`) |
| 브랜치 전략은? | `dev`에서 독립적으로(`f/cross-platform` 위에 쌓지 않음) |
