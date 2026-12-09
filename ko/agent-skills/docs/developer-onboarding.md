# 개발자 온보딩

이 가이드는 agent-skills 저장소 **자체**에서 작업하는 사람을 위한 문서입니다. 스킬을 기여하거나, 문서를 고치거나, 평가(eval) 하네스를 개선하는 경우입니다. 스킬을 *사용*해서 자기 프로젝트에 적용하려는 것이라면 [getting-started.md](getting-started.md)를 보세요.

규칙집이 아니라 안내 투어입니다. 규칙은 [CONTRIBUTING.md](../CONTRIBUTING.md)(기여 워크플로), [skill-anatomy.md](skill-anatomy.md)(스킬 형식), [evals/README.md](../evals/README.md)(평가 프레임워크)에 있습니다. 이 문서는 각 문서를 언제 읽어야 하는지, 그리고 각 부분이 어떻게 맞물리는지를 알려 줍니다.

---

## 1. 멘탈 모델

이 저장소에는 조합할 수 있는 다섯 계층이 있습니다. 각 계층이 *무엇을 위한 것인지* 이해하면 기여할 때 가장 흔한 실수(스킬에 참고 자료를 넣는 것, 다른 페르소나로 분기하는 페르소나를 만드는 것, 스킬끼리 내용을 중복하는 것)를 막을 수 있습니다.

| 계층 | 위치 | 역할 | 한 단어로 |
|---|---|---|---|
| **스킬** | `skills/<name>/SKILL.md` | 검증 관문이 있는 단계별 워크플로 | *어떻게* |
| **페르소나** | `agents/<role>.md` | 관점과 출력 형식을 가진 역할 | *누가* |
| **명령** | `.claude/commands/`, `.gemini/commands/`, `commands/` | 사용자가 직접 쓰는 진입점이자 오케스트레이션 계층 | *언제* |
| **참고 자료** | `references/*.md` | 스킬이 필요할 때 가져다 쓰는 체크리스트 | *무엇을 확인할지* |
| **평가** | `evals/cases/<name>.json` | 스킬이 제대로 트리거되고 동작한다는 증거 | *작동하는가* |

처음부터 새겨 둘 만한 구조 규칙이 두 가지 있습니다.

- **오케스트레이터는 사용자(또는 슬래시 명령)입니다.** 페르소나는 다른 페르소나를 호출하지 않습니다. 권장하는 다중 페르소나 패턴은 병렬 분기 후 병합 단계를 두는 방식뿐입니다([references/orchestration-patterns.md](../references/orchestration-patterns.md) 참고).
- **중복하지 말고 참조하세요.** 스킬은 내용을 다시 쓰지 않고 다른 스킬이나 `references/`로 연결합니다. 이 문서를 포함한 문서에도 같은 규칙이 적용됩니다.

사람들이 자주 헷갈리는 범위 문제가 하나 있습니다. 저장소 루트의 `AGENTS.md`와 `CLAUDE.md`는 *이 저장소*에서 작업하는 에이전트를 위한 설정입니다. 재사용할 자산이 아니며, 설치 안내서는 사용자에게 이 파일을 자기 프로젝트로 복사하라고 안내해서는 안 됩니다. 재사용할 자산은 스킬입니다.

명령은 세 개의 병렬 디렉터리(Claude Code, Gemini CLI, Antigravity)에 있습니다. 하나를 수정하면 CI가 세 곳 모두의 일치 여부를 검사합니다. §3을 보세요.

## 2. 로컬 환경 설정

```bash
git clone https://github.com/addyosmani/agent-skills.git
cd agent-skills
```

빌드 단계도 `package.json`도 없고, 검증기는 평범한 Node 스크립트입니다. 필요한 것은 다음과 같습니다.

- `scripts/` 검증기를 위한 **Node 24**(CI가 고정한 버전)
- 훅 회귀 테스트를 위한 **bash**(`jq`도 권장)
- 스킬을 제안하기 전에 중복 PR을 확인하기 위한 **`gh` CLI**
- 3단계 행동 평가를 로컬에서 실행하려는 경우에만 **Claude Code**

로컬 체크아웃으로 팩을 직접 시험해 보려면 이렇게 합니다.

```bash
claude --plugin-dir /path/to/agent-skills
```

## 3. 검증 루프

이 저장소는 자기가 만든 것을 직접 씁니다. 스킬에서 검증은 타협할 수 없고, 저장소에 대한 기여에서도 마찬가지입니다. CI가 Claude Code CLI 없이 실행하는 모든 검사는 로컬에서 몇 초 만에 실행할 수 있습니다. 아래는 각 검사가 다루는 범위별로 묶은 전체 목록입니다(워크플로에서는 여러 작업으로 나뉘어 있습니다).

```bash
# Tier 1, structural: frontmatter, naming, required sections, layout and line budget
node scripts/validate-skills.js

# Links from skills to references/ resolve, including #anchor fragments
node scripts/validate-reference-links.js

# Every plugin manifest carries the same version
node scripts/validate-versions.js

# Command parity and description sync across the three command directories
node scripts/validate-commands.js

# Spec/plan/todo artifact paths agree across every command surface and the docs
node scripts/validate-artifact-paths.js

# Unit tests for the validators and the eval runner
# (on PowerShell, list the files instead of using the globs)
node --test scripts/*-test.js scripts/lib/*-test.js

# Tier 2, trigger & routing: positive prompts rank top-k, negatives don't collide.
# CI enforces the rank-1 floor, so run it the way CI does.
node scripts/run-evals.js --min-rank1 95

# Tier 3, behavioral (on demand, spends tokens; --dry-run prints the plan)
node scripts/run-evals.js --behavioral <skill-name> --dry-run

# Hook regression tests, required if you touch anything under hooks/ or
# skills/using-agent-skills/SKILL.md (the session-start script embeds that file)
bash hooks/session-start-test.sh
bash hooks/sdd-cache-test.sh
bash hooks/simplify-ignore-test.sh
```

CI는 이 검사들을 Ubuntu에서 실행한 다음, 검증기와 단위 테스트를 macOS와 Windows에서 다시 실행해 경로 처리와 줄바꿈도 검증합니다. 위 블록에 없는 작업이 두 개 더 있는데, 둘 다 Claude Code CLI가 필요합니다. `claude plugin validate .`는 마켓플레이스와 플러그인 매니페스트를 검사하고, 마켓플레이스 설치(`claude plugin marketplace add ./` 후 `claude plugin install agent-skills@addy-agent-skills --scope user`)는 체크아웃에서 플러그인이 설치되는지를 증명합니다. `plugin.json`, `.claude-plugin/` 매니페스트, 또는 설치 경로가 읽는 것을 수정했다면 이 둘도 실행하세요. 워크플로에 단계가 추가되면 이 블록에도 같은 줄이 추가되어야 합니다. 둘이 어긋난다면 [워크플로 파일](../.github/workflows/test-plugin-install.yml)이 기준입니다.

평가의 세 단계는 하네스를 직접 건드리지 않더라도 이해해 둘 가치가 있습니다. 2단계가 빨갛게 나오면 대개 평가가 아니라 *스킬의 description을 고치라*는 뜻이기 때문입니다. 2단계는 라우팅을 어휘 수준에서 근사한 것(description에 대한 어간 추출 TF-IDF)이며, 목표로 하는 실패 유형은 두 가지입니다. 사용자가 실제로 쓰는 어휘가 description에 없는 경우, 그리고 description이 너무 넓어서 정답 스킬보다 순위가 높게 나오는 경우입니다. 전체 설계, 스키마, 신뢰 수준 규칙은 [evals/README.md](../evals/README.md)에 있습니다.

PR을 올리기 전에는 관련된 부분을 항상 실행하세요. 1단계 + 2단계 + 명령 일치 검사를 모두 통과한 PR은 검토할 수 있습니다. 그렇지 않은 PR은 내용을 읽기도 전에 형식적인 문제로 반려됩니다.

## 4. 기여 경로

### 경로 1: 기존 스킬 고치기·개선하기(가장 흔하고, 첫 PR로 가장 좋습니다)

1. 변경은 집중해서 최소한으로 하고, 스킬의 구조와 어조를 유지합니다.
2. 머리말의 `description`을 바꿨다면 2단계에 영향이 있을 수 있습니다. `node scripts/run-evals.js`를 실행해 그 스킬의 트리거 프롬프트가 여전히 순위에 들어가는지 확인합니다.
3. 1단계를 실행해 머리말이 여전히 유효한지 확인합니다.

### 경로 2: 새 스킬 제안하기(기준이 더 높으므로 사전 점검을 하세요)

카탈로그가 이미 수명 주기 대부분을 다루고 있으므로, 빈틈이 있다는 입증 책임은 제안하는 쪽에 있습니다. 무엇이든 쓰기 전에 [CONTRIBUTING.md](../CONTRIBUTING.md#before-proposing-a-new-skill)의 사전 점검을 실행하세요. 카탈로그를 검색하고, 열린 PR을 확인하고(`gh pr list --state open`, 거의 중복되는 묶음이 이미 있습니다), 아이디어가 [skill-anatomy.md](skill-anatomy.md)에 맞는지 확인하고, PR 설명에서 빈틈이 있는 이유를 분명히 밝히세요. 기존 스킬과 겹친다면 새 디렉터리보다 그 스킬을 집중해서 수정하는 편이 낫습니다.

새 스킬은 파일 하나가 아니라 묶음으로 들어갑니다. `skills/<kebab-case-name>/SKILL.md`, 짝이 되는 `evals/cases/<name>.json`, 그리고 실행 가능한 도우미가 있을 때만 `scripts/` 디렉터리입니다(참고 자료는 `references/`에 두며, 스킬 안에는 절대 두지 않습니다). 정확한 머리말 규칙, 절 구조, 평가 케이스 최소 기준은 [CONTRIBUTING.md](../CONTRIBUTING.md#structure)와 [skill-anatomy.md](skill-anatomy.md)에 있습니다. 두 문서가 어긋나지 않도록 이 투어가 아니라 그 문서에서 가져오세요.

찾아보는 대신 새겨 둘 점이 하나 있습니다. 트리거 프롬프트를 쓸 때는 사용자가 실제로 말하는 방식으로 바꿔 쓰세요. description을 그대로 프롬프트에 복사하면 평가를 속이는 것이고, 아무것도 알려 주지 못합니다.

### 경로 3: 문서, 참고 자료, 하네스

- 문서와 스킬은 **영어만** 받습니다. 번역은 원문과 어긋나기 때문에 받지 않습니다([CONTRIBUTING.md](../CONTRIBUTING.md#translations)에 근거가 있습니다).
- `scripts/run-evals.js`나 평가 스키마를 바꿀 때는 skill-creator의 `evals.json` 스키마와 호환되도록 유지해야 합니다(행동 평가 단계에 그대로 채택했으며, 이 호환성은 우연이 아니라 의도한 기능입니다).
- `hooks/`나 `skills/using-agent-skills/SKILL.md`(세션 시작 스크립트가 이 파일을 내장합니다)를 건드리면 훅 회귀 테스트 세 개(§3)가 필요합니다. `scripts/`를 건드리면 그 단위 테스트가 필요합니다.

## 5. PR 전 체크리스트

- [ ] 1단계 통과: `node scripts/validate-skills.js`, 그리고 `references/`로 연결하는 스킬을 건드렸다면 `node scripts/validate-reference-links.js`도
- [ ] CI가 실행하는 방식으로 2단계 통과: `node scripts/run-evals.js --min-rank1 95`
- [ ] 명령 디렉터리를 건드렸다면 명령 일치와 산출물 경로 검사 통과: `node scripts/validate-commands.js`와 `node scripts/validate-artifact-paths.js`
- [ ] `scripts/`를 건드렸다면 단위 테스트 통과: `node --test scripts/*-test.js scripts/lib/*-test.js`
- [ ] `hooks/`나 `using-agent-skills`를 건드렸다면 훅 테스트 통과: `bash hooks/session-start-test.sh`, `bash hooks/sdd-cache-test.sh`, `bash hooks/simplify-ignore-test.sh`
- [ ] 새 스킬 → 트리거/행동 최소 개수를 채운 평가 케이스 파일이 있음
- [ ] 새 스킬 → PR 설명에 빈틈이 있는 이유를 밝히고, 카탈로그와 열린 PR을 확인함
- [ ] 중복된 내용이 없고, 대신 상호 참조를 사용함
- [ ] 변경이 작고 집중되어 있음(저장소 자체의 `code-review-and-quality` 변경 크기 지침이 여기서의 기여에도 적용됩니다)

## 6. 권장 읽기 순서

1. [README.md](../README.md): 카탈로그와 수명 주기 다이어그램(10분)
2. `skills/using-agent-skills/SKILL.md`: 에이전트 쪽에서 본 라우팅의 작동 방식
3. 잘 정립된 스킬 하나를 처음부터 끝까지(예: `test-driven-development`): 예시를 통해 구조를 체득합니다
4. [skill-anatomy.md](skill-anatomy.md): 이제 맥락을 알고 읽는 형식 명세
5. [evals/README.md](../evals/README.md): 세 단계와 케이스 형식
6. [CONTRIBUTING.md](../CONTRIBUTING.md) + [AGENTS.md](../AGENTS.md): 규칙과, 저장소 범위의 에이전트 설정
