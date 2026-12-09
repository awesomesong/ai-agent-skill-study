# 스킬 평가(Skill Evals)

이 저장소의 스킬이 실제로 동작하는지 측정하는 방법을 설명합니다. 스킬이 필요할 때 **트리거**되는지, 서로 **구분**되는지, 각 스킬이 약속한 대로 에이전트의 **행동을 바꾸는지**를 확인합니다.

## 선행 사례(그리고 우리가 채택한 것)

`SKILL.md` 스킬을 평가하는 단일한 커뮤니티 표준은 아직 없지만, 두 가지 접근이 앞서 있습니다.

- **Anthropic의 skill-creator v2**는 스킬마다 `evals.json`(프롬프트 + `expectations[]`, 대화 기록으로 채점)을 두고, 샘플 프롬프트에 대한 설명(description)의 트리거 정확도를 테스트합니다. 우리는 행동 평가 단계에 이 [`evals.json` 스키마](https://github.com/anthropics/skills/tree/main/skills/skill-creator)를 채택하고, 채점 대상 산출물을 고르는 선택 필드 `kind` 하나를 더했습니다.
- **Superpowers**(obra)는 bash + `claude -p` + 프롬프트 픽스처와 채점 스크립트로 스킬을 테스트합니다. 우리의 행동 평가 실행기도 같은 헤드리스 `claude` 방식을 따르며, 채점 기준은 `expectations[]`에서 가져옵니다.

두 방식 모두 제공하지 않는 것이 여러 스킬로 이루어진 *카탈로그*에 대한 **결정적이고 CI에서 안전한** 검사입니다. 각 스킬의 설명에 사용자가 실제로 쓰는 어휘가 들어 있는지, 두 스킬의 설명이 서로 충돌하지 않는지를 보는 검사입니다. 아래의 2단계가 그것이며, 이 저장소가 더한 부분입니다.

## 세 단계

| 단계 | 검사 내용 | 실행 | 비용 |
|---|---|---|---|
| 1. 구조 | 머리말, 이름 규칙, 필수 섹션, 구성과 줄 수 예산, `references/` 링크, 명령 일치, 산출물 경로, 매니페스트 버전 | CI (`validate-skills.js`, `validate-reference-links.js`, `validate-commands.js`, `validate-artifact-paths.js`, `validate-versions.js`) | 무료 |
| 2. 트리거와 라우팅 | 긍정 프롬프트는 해당 스킬을 상위 k위에 올리고, 부정 프롬프트는 그렇지 않으며, 두 설명이 거의 겹치지 않음 | CI (`run-evals.js --min-rank1 95`) | 무료 |
| 3. 행동 | 스킬을 따르는 에이전트가 `expectations[]`를 충족함 | 필요할 때 (`run-evals.js --behavioral`) | 토큰 |

2단계는 라우팅을 **어휘 수준에서 근사**한 것입니다(설명에 대한 어간 처리된 TF-IDF). 의미는 판단하지 못하며 그건 3단계의 몫입니다. 다만 실제 트리거 버그의 대부분을 차지하는 두 가지 실패 유형을 잡아냅니다. 사용자가 쓰는 어휘가 설명에 빠진 경우(거짓 음성), 지나치게 넓은 설명이 올바른 스킬보다 앞서는 경우(거짓 양성)입니다. 2단계 실패는 대개 평가가 아니라 *설명을 고치라*는 뜻입니다.

## 실행

```bash
# 2단계 — 결정적이며 CI에서 실행됩니다
node scripts/run-evals.js
node scripts/run-evals.js --min-rank1 95  # 현재 라우팅 하한선을 강제합니다

# 3단계 — 행동 평가. 각 평가를 헤드리스 claude로 실행한 뒤 채점합니다
node scripts/run-evals.js --behavioral test-driven-development            # 토큰을 소비합니다
node scripts/run-evals.js --behavioral test-driven-development --dry-run  # 계획만 출력합니다
node scripts/run-evals.js --behavioral test-driven-development --eval 1   # 사례 1만 실행합니다
```

`--eval <id>`는 정수 `id`(`0` 포함)로 행동 사례 하나를 선택하며 `--dry-run`과도 함께 쓸 수 있습니다. 알 수 없거나 유효하지 않은 ID는 실행 전에 실패하고, 선택자를 생략하면 예전처럼 모든 사례를 실행합니다.
알 수 없는 옵션, 중복된 플래그, 예상치 못한 인자, 누락되었거나 유효하지 않은 값은 평가가 하나라도 실행되기 전에 실패합니다. `--dry-run`은 `--behavioral`이 필요하고, `--min-rank1`은 결정적 실행에만 적용됩니다.

3단계는 두 가지 행동 산출물 종류(kind)를 지원합니다. 기본값은 `execution`입니다. 각 평가는 일회용 git 저장소에서 실행되고, `files[]`의 실제 프로젝트 입력이 `evals/fixtures/`에서 꺼내져 기준선으로 커밋되며, 채점자는 도구 호출을 포함한 `--output-format stream-json --verbose` 전체 실행 기록을 판단합니다. `dialogue`는 산출물이 대화 그 자체인 스킬을 위한 것으로, 픽스처가 필요 없고 채점자는 파일 편집이나 명령 없이 어시스턴트의 대화 차례를 판단합니다. `dialogue`를 주장하는 것은 사람이 검토하는 예외이지, 실행형 스킬의 일반적인 탈출구가 아닙니다.

실행기는 스킬 디렉터리의 별도 임시 복사본과 공유 루트 `references/`를 저장소 기준 상대 구성을 유지한 채 읽을 수 있습니다. 제공되는 스킬 텍스트에는 이 기준 디렉터리가 명시됩니다. 이 자원들은 픽스처의 Git 기준선 밖에 있으며 실행이 끝나면 제거됩니다. 쓸 수 있다는 사실만으로 사용했음이 증명되지는 않습니다. 참조를 여는 일이 중요하다면 기록(trace)에 대한 기대 항목을 추가하세요.

실행기는 명시적인 권한 모드(`--permission-mode acceptEdits`와 사전 승인된 도구 목록)로 실행되므로, 실행형 평가는 거부당해 말로만 서술하는 대신 파일을 편집하고, 명령을 실행하고, diff를 확인하고, 커밋까지 실제로 할 수 있습니다. 기록은 채점자 프롬프트에서 신뢰할 수 없는 데이터로 울타리가 쳐지고 stdin으로 채점자에게 전달됩니다(기록이 수 메가바이트가 될 수 있어 argv로는 OS 인자 크기 제한에 걸립니다). 실행기와 채점자 호출에는 타임아웃이 있고, 채점자 출력은 JSON인지 검증된 뒤 skill-creator의 `grading.json` 형태로 `evals/results/`(gitignore 대상)에 기록됩니다. 규율형 스킬에는 시간 압박, 매몰 비용, 권위 압박을 다루는 압박 사례도 포함됩니다. 이 사례들은 프롬프트가 절차를 건너뛰라고 주장해도 워크플로가 유지되는지 검증합니다.

완료된 실행기 스트림만 채점자에게 전달됩니다. 성공적인 종료 결과가 명시되어야 하고, 권한 거부가 없어야 하며, 모든 도구 호출에 반환된 관찰 결과가 있어야 합니다. 반환된 실패한 탐침(probe)은 완료 전에 복구될 수도 있습니다. 실패했거나 불완전한 실행은 사례의 결과 슬롯 옆에 `.execution.raw.txt`와 `.execution.error.txt`를 남기고, 점수를 내지 않으며, 이후 사례를 멈추지 않습니다. 이 최신 시도의 진단 파일은 해당 사례를 다시 실행하면 지워집니다.
채점자 타임아웃과 그 밖의 하위 프로세스 실패는 완료된 기록을 `.execution.raw.txt`에, 부분적인 채점자 출력을 `.grading.raw.txt`에, 오류를 `.grading.error.txt`에 남깁니다. 남은 사례는 계속 실행되고 명령은 0이 아닌 코드로 종료합니다. 사례를 다시 실행하면 이전 실패 산출물이 지워집니다. `--record`를 쓸 때와 `--regrade`에서는 실패도 기록 옆의 채점 시도에 상태 `error`로 보관되므로 채점 시도가 사라지지 않습니다.

### 한 번 기록하고, 바뀐 평가 기준으로 다시 채점하기

나중에 채점하려고 생성 결과를 보관하려면 `--record`를 쓰고, 요청하는 실행기와 채점자 모델을 고정하려면 `--model`을 씁니다.

```bash
node scripts/run-evals.js --behavioral documentation-and-adrs --record --model <model>
node scripts/run-evals.js --regrade <printed-record-path> --rubric evals/cases/documentation-and-adrs.json --model <model>
```

기록은 선택 사항입니다. 각 평가는 채점자를 호출하기 **전에** `evals/results/`에 고유한 `*.record.json`을 기록합니다. 여기에는 정확한 stream-json 기록, 스킬 텍스트, 원래의 평가, 생성 시각, 요청한 모델, 관찰된 실행기 모델(있는 경우), Claude Code 버전(알 수 없으면 `null`), 그리고 이 증거의 SHA-256 다이제스트가 들어 있습니다. 기존의 최신 실행 `*.grading.json` 출력도 평소처럼 기록됩니다. 불완전하게 멈춘 실행은 채점되지 않으며 기록도 남지 않습니다. 이 로컬 기록에는 전체 대화 기록이 담겨 있고 픽스처 데이터가 포함될 수 있으므로, 공유하기 전에 검토하세요.

기록에는 실행기에 준비해 둔 항목이 나열됩니다. `staged`에는 스킬 디렉터리와 루트 `references/`에서 복사된 모든 파일이, 저장소 구성에서의 경로와 실행기 실행 전에 계산된 바이트의 SHA-256과 함께 들어 있습니다. 이는 하니스가 제공한 파일을 설명할 뿐 에이전트가 실제로 읽은 파일이 아니며, 임의의 파일 시스템이나 네트워크 접근의 목록도 아닙니다. 재생(replay)을 하려면 이 목록에 기록된 스킬 텍스트와 일치하는 해당 스킬의 `SKILL.md`가 포함되어야 하고, 경로는 `skills/<name>/` 또는 `references/` 아래에 있어야 합니다.

재채점은 위의 전체 사례 파일 형식을 사용하며 기록된 스킬과 평가 ID를 선택합니다. 달라질 수 있는 것은 `expectations`와 `expected_output`뿐이고, 채점자는 일반 실행과 마찬가지로 `expectations`를 채점합니다. 바뀐 과제나 수정된 기록은 Claude를 호출하기 전에 거부됩니다. 다이제스트는 우발적인 변경을 감지할 뿐 진본임을 보증하지는 않습니다. 증거와 다이제스트를 모두 고치면 대체할 수 있습니다. 재생은 오늘의 스킬이나 픽스처를 불러오지 않고 저장된 증거를 사용하며, 결과를 현재 스킬의 새 테스트가 아니라 **과거(historical)** 결과로 표시합니다. 기록을 고정하면 생성의 분산이 사라지지만, LLM 채점은 여전히 달라질 수 있습니다.

모든 채점 시도는 기록 옆에 자기만의 `*.record.json.attempt-<id>.json`을 갖습니다. 여기에는 평가 기준, 모델 요청, CLI 버전, 시각, 원본 출력과 파싱된 채점 결과(또는 오류)가 담겨 있습니다. 채점자의 실제 모델은 텍스트 응답으로는 알 수 없으므로 `unknown`으로 남습니다. 재생은 기록, 이전 시도, 최신 실행 채점 파일을 절대 덮어쓰지 않습니다. 채점이 실패하면 생성 비용을 다시 치르지 않고 `--regrade`로 다시 시도하세요. `--dry-run`은 Claude를 호출하거나 파일을 쓰지 않고 계획을 검증해 출력합니다. 기록 없이 실행된 예전 실행은 기록으로 복원할 수 없습니다.

## 플러그인 평가 (Claude Code)

`claude plugin eval`(Claude Code 2.1.269 이상)은 플러그인 전체와 모든 스킬을 한꺼번에 불러오고, `evals/plugin/` 아래의 사례를 실행하며, 각 사례를 플러그인이 있을 때와 없을 때로 나누어 채점합니다. 2단계를 대체하는 것이 아니라 보완합니다. 2단계는 설명에 사용자가 쓰는 어휘가 들어 있는지 확인하고, 이 평가는 Claude Code의 자체 라우터가 자연스러운 프롬프트에서 스킬을 고르는지, 그리고 스킬이 답변에 무엇을 더하는지(`Δ` 열)를 확인합니다.

```bash
claude plugin eval . --no-publish                                          # 모든 사례, 두 구성, 각 3회 실행
claude plugin eval . --case code-review-fires --runs 1 --ablation none     # 사례 하나를 저렴하게 한 번 반복
```

사례는 `prompt.md`(머리말: 차례와 도구 제한, 본문: 그대로 전송되는 프롬프트)와 `graders/` 아래 파일 하나당 채점자 하나가 담긴 디렉터리입니다. 보고서는 `evals/plugin/results/<timestamp>/`에 저장되며 이미 gitignore되어 있습니다. 모든 실행과 모든 `llm` 채점자는 당신의 계정으로 이루어지는 실제 모델 호출이므로, 3단계와 마찬가지로 필요할 때만 실행하고 CI에서는 절대 실행하지 않습니다.

두 가지 규칙으로 정직성을 지킵니다. 매니페스트의 `experimental.evals` 키가 검색 범위를 `evals/plugin/`으로 한정하므로, `evals/` 아래 다른 곳의 픽스처가 사례로 읽히는 일은 없습니다. 그리고 `tool_used: Skill` 채점자는 스킬이 실행되었는지만 알려 주므로, 두 구성 비교 실행에서는 점수에서 제외됩니다. 따라서 답변 자체를 보는 채점자와 짝지어 쓰세요. `code-review-fires`가 그 패턴을 보여 줍니다. 실행 여부 지표, 스킬의 심각도 분류(Critical, Required, Nit, Optional, Consider, FYI)가 제목이나 라벨로 쓰였는지 보는 무료 `regex` 채점자, 그리고 심어 둔 off-by-one 오류를 보는 `llm` 판정자 하나로 이루어집니다. `code-review-stays-quiet`는 정밀도 검사입니다. 검토 스킬은 테스트 우선 요청에서 실행되면 안 되고 `Δ`는 0일 것으로 기대되며, 점수에 반영되지 않는 두 번째 지표가 대신 test-driven-development가 실행되는지를 기록합니다.

첫 실행에서 배운 것(Claude Code 2.1.278, claude-opus-5). 스킬 호출은 확률적입니다. 이 사례가 쓰는 표현에서 검토 스킬은 7번 중 5번 실행되었고, test-driven-development는 테스트 우선 프롬프트에서 7번 중 2번 실행되었습니다. 그러니 종료 코드가 아니라 `Δ`와 보고서를 읽거나, 문서의 CI 예시처럼 `--threshold 0.8`을 넘기세요. 한 번은 검토 스킬이 실행되지 않았는데도 답변이 스킬의 심각도 분류를 제목으로 썼습니다. 기준선 실행 아홉 번에서는 한 번도 없던 일이므로, 불러온 스킬 설명이 호출 없이도 답변을 형성할 수 있습니다. 표현이 중요하며, 설명이 그 지렛대입니다. 원래 설명에서는 "Review this diff before I merge it", "Can you do a proper code review of this change before I merge it?", "Review this pull request for me before it goes into main"이 스킬을 거의 실행시키지 못했습니다. 모델은 스스로 diff를 검토했고, 유능했지만 판정도, 심각도 단계도, 다섯 축 검토도 없었습니다. 스킬이 무엇을 더하는지 설명하는 것은 도움이 되지 않았고, diff와 풀 리퀘스트를 따로 명시하는 것도 마찬가지였습니다. 차이를 만든 것은 diff가 인라인으로 붙여져 있어도 스킬이 적용된다고 말하는 것이었습니다. 모델이 "내가 그냥 하면 되겠네"라고 취급하던 바로 그 경우입니다. 모델을 고정한 claude-opus-5-5에서 이 절 하나가 네 가지 검토 표현의 실행을 27번 중 7번에서 27번 중 21번으로 끌어올렸고, 인접한 아홉 개의 실행 금지 프롬프트는 양쪽 모두 27번 중 0번으로 유지했으며, 가장 평이한 표현을 9번 중 0번에서 9번 중 3번으로 올렸습니다. 나아졌지만 해결된 것은 아닙니다. `code-review-stays-quiet-on-commit-message`는 이 절을 지키는 사례입니다. 커밋 메시지를 요청하며 붙여 넣은 diff가 검토 스킬을 실행시키면 안 됩니다. 같은 날 얻은 실용적인 규칙 하나는, 숫자를 보고할 때마다 `--model`을 고정하고 Claude Code 버전을 기록하라는 것입니다. CLI가 스스로 업데이트되고 기본 모델도 아침과 저녁 사이에 두 번 바뀌었기 때문입니다. #714 이후 수명주기 명령은 사용자만 호출할 수 있으므로 모델은 스킬에 직접 도달하며, `tool_used: Skill` 채점자는 스킬 이름만 비교합니다.

같은 지렛대를 test-driven-development에 적용했습니다(claude-opus-5-5 고정, 프롬프트당 여섯 번 실행). 원래 설명에서 "Add unit tests for this function", "Fix this bug ... here is the function", "Change this function so that size can never exceed 100"은 각각 6번 중 0번 스킬을 실행시켰고, 절차 중심인 "Write a failing test for this bug before we fix it"은 6번 중 6번 실행시켰습니다. 모델은 테스트나 수정을 곧바로 작성했습니다. 여기서는 설명의 끝부분만으로는 충분하지 않았고, 세 가지 요청을 명시하면서 코드가 인라인으로 붙여져 있고 요청에 테스트가 언급되지 않아도 스킬이 적용된다고 말하는 것이 효과가 있었습니다. 이 절은 네 프롬프트를 24번 중 6번에서 24번 중 19번으로 끌어올렸고(테스트 추가 6/6, 버그 수정 6/6, 동작 변경 1/6), 시도한 모든 변형에서 인접한 여덟 개의 실행 금지 프롬프트를 24번 중 0번으로 유지했습니다. 한 줄짜리 동작 변경이 바닥입니다. 기록을 보면 도구 호출 없는 한 차례 편집일 뿐이며, 모델은 그것에 절차를 고려하지 않습니다. `tdd-fires-on-pasted-bug`와 `tdd-stays-quiet-on-debug`는 그 절을 위한 짝입니다. 앞의 것은 붙여 넣은 버그에서 스킬이 실행되고 답변이 수정 전에 실패하는 테스트로 버그를 재현하는지 확인하고, 뒤의 것은 diff와 함께 온 "무엇이 깨졌나" 질문이 TDD 스킬을 끌어들이지 않는지 확인합니다. 앞의 사례에서 스킬은 모든 실행에서 실행되었지만, 답변이 실패하는 테스트를 수정보다 앞에 둔 경우는 플러그인이 있을 때 4번 중 2번, 없을 때 3번 중 0번이었습니다. 판정자는 일부러 엄격합니다. 그 순서가 바로 스킬이 더하는 것이기 때문이며, 놓친 경우(수정 먼저, 그다음 옛 코드에서 실패했을 것이라는 설명을 단 테스트)는 아무것도 실행할 셸이 없는 세션에서 나타난 스킬의 준수 격차이지 라우팅 문제가 아닙니다.

같은 지렛대를 code-simplification에 적용했습니다(claude-opus-5-5 고정, Claude Code 2.1.296, 설명당 프롬프트당 세 번 실행). 원래 설명에서 "Simplify this function, it works but it is hard to read", "Clean this up, it works but it has grown hard to follow", "Reduce the nesting in this function"은 각각 함수를 붙여 넣었을 때 스킬을 3번 중 0번 실행시켰고, 모델은 코드를 곧바로 다시 썼습니다. 이 절은 그 세 가지 요청을 명시하고, 코드가 인라인으로 붙여져 있고 다른 것을 바꿀 필요가 없어도 스킬이 적용된다고 말합니다. 이 절은 세 프롬프트를 9번 중 0번에서 9번 중 8번으로(단순화 3/3, 정리 2/3, 중첩 3/3) 끌어올렸고, 코드를 붙여 넣은 인접한 다섯 개의 실행 금지 프롬프트(빠르게 만들기, 테스트 추가, 검토, 커밋 메시지, 무엇이 깨졌나)는 양쪽 모두 15번 중 0번으로 유지했습니다. `simplify-fires-on-pasted-function`과 `simplify-stays-quiet-on-make-it-fast`가 그 절을 위한 짝입니다. 앞의 사례는 붙여 넣은 `normalizeTags`에서 스킬이 더하는 것을 채점합니다. 두 구성 모두 같은 더 짧은 함수를 만들어 내고, 가장 뻔한 재작성은 원래 코드라면 무시했을 Set을 읽습니다. 그래서 판정자는 답변이 모든 입력에서 원래 결과를 유지하거나 어디서 다른지 밝히는지, 그리고 바꿔 넣기 전에 기존 테스트를 실행하라고 안내하는지를 확인합니다. 플러그인이 있을 때 스킬은 3번 중 3번 실행되었고, 두 답변은 차이를 밝혔으며 하나는 그것을 피하려고 인덱스 루프를 유지했고, 셋 모두 테스트 실행을 요청했습니다. 플러그인이 없을 때는 한 답변이 차이를 밝혔고, 둘은 모든 입력에서 같은 결과라고 주장했으며, 테스트 실행을 요청한 답변은 없었습니다. 그래서 판정자는 플러그인이 있을 때 3번 중 3번, 없을 때 3번 중 0번을 통과시켰습니다. 동작 변경이 있으면 곧바로 실패시키던 이 채점자의 첫 표현은 정직한 답변에 3번 중 0번, 침묵한 답변에 3번 중 3번을 주었습니다. 그러므로 채점할 것은 단순한 동등성이 아니라 차이의 공개와 검증 단계입니다. 두 번째 사례는 붙여 넣은 코드에 대한 속도 불만이 단순화 스킬을 끌어들이지 않는지 확인합니다.

#714가 수명주기 명령을 사용자 호출 전용으로 만든 뒤 다시 실행했습니다(claude-opus-5-5 고정, Claude Code 2.1.312, 사례당 세 번 실행, 달라진 두 사례는 여섯 번). 명령을 지명하는 `Skill` 호출은 더 이상 일어날 수 없으므로, 모든 `tool_used: Skill` 패턴에서 명령 이름을 뺐습니다. `code-review-fires`는 3번 중 3번, `simplify-fires-on-pasted-function`은 6번 중 6번 실행되었고, 모든 stays-quiet 사례는 0으로 유지되었습니다. `tdd-fires-on-pasted-bug`는 6번 중 1번 실행되었는데, #678이 2.1.283에서 측정했을 때는 6번 중 6번이었고, 여섯 번 중 다섯 번은 도구 호출이 전혀 없는 한 차례 직접 답변이었습니다. 원인은 #714가 아닙니다. 측정을 위해 `/test`에서 `disable-model-invocation`을 제거해도 같은 사례가 6번 중 0번 실행되었습니다. 절은 바뀌지 않았고, 그 밑의 라우터가 2.1.283과 2.1.312 사이에 바뀌었습니다. 위의 test-driven-development 수치는 해당 CLI 버전의 것으로 보세요. 버전을 고정하는 이유가 바로 이것입니다.

같은 지렛대를 git-workflow-and-versioning에 적용했습니다(claude-opus-5-5 고정, Claude Code 2.1.312, 설명당 프롬프트당 세 번 실행). 원래 설명에서 "write me a commit message for this diff", "write the changelog entry for this diff", "split this into commits for me"는 각각 diff를 붙여 넣었을 때 스킬을 3번 중 0번, 3번 중 0번, 3번 중 1번 실행시켰습니다. 모델은 메시지를 한 차례에 바로 작성했습니다. 이 절은 세 가지 요청을 명시하고, diff가 인라인으로 붙여져 있고 메시지를 diff만 보고 쉽게 쓸 수 있어 보여도 스킬이 적용된다고 말합니다. 이 절은 세 프롬프트를 6번 중 6번, 3번 중 3번, 3번 중 3번으로 끌어올렸고, 같은 diff를 붙여 넣은 인접한 세 개의 실행 금지 프롬프트(검토, 테스트 추가, 단순화)는 9번 중 0번으로, 붙여 넣은 diff에 대한 "what broke?"는 6번 중 0번으로 유지했습니다. 메시지에 담겨야 할 내용까지 풀어 쓴 더 긴 절은 실행 횟수는 같았지만 스킬 자신의 "Resolve the merge conflict on this feature branch"를 2단계에서 2위로 밀어냈으므로, 더 짧은 쪽을 유지합니다. `gitflow-fires-on-commit-message`와 `gitflow-stays-quiet-on-what-broke`가 한 쌍입니다. 앞의 사례는 재시도 루프와 서식 도우미라는 서로 무관한 두 변경이 담긴 diff를 붙여 넣고, 판정자는 스킬이 더하는 것을 채점합니다. 유형이 있는 제목, diff를 되풀이하지 않고 이유를 말하는 본문, 그리고 두 관심사를 별도 커밋으로 나누는 것입니다. 두 구성 모두 분리해야 함을 알아챕니다. 플러그인이 있으면 모든 답변이 유형이 있는 제목과 이유를 말하는 본문도 쓰고, 없으면 하나도 쓰지 않았습니다. 그래서 판정자는 플러그인이 있을 때 6번 중 5번, 없을 때 3번 중 0번을 통과시켰습니다. 두 번째 사례는 "what broke?" 질문과 함께 붙여 넣은 diff가 git 스킬을 끌어들이지 않는지 확인합니다.

현재 라우터에 맞게 다시 조정한 test-driven-development 절입니다(별도 표기가 없으면 claude-opus-5-5 고정, Claude Code 2.1.319, 표현당 여섯 번 실행). #678의 절은 붙여 넣은 버그 프롬프트에서 2.1.283에서는 6번 중 6번, 2.1.312에서는 12번 중 1번 실행되었고, 놓친 경우는 모두 도구 호출 없는 한 차례 직접 수정이었습니다. #756이 #714를 원인에서 배제했습니다. 2.1.319에서 다섯 가지 표현을 측정했고 효과가 있는 것은 하나뿐이었습니다. 코드를 읽으면 답이 뻔해 보일 수 있다고 말하는 절 다음에, 스킬은 실패하는 테스트를 먼저 쓰고 함수는 그다음에 바꾸며 변경만 단독으로 하는 일은 결코 없다는 문장을 붙인 것이 6번 중 6번(2.1.312에서는 9번 중 9번) 실행되었습니다. 그 아이디어를 트리거 안에 넣으려는 모든 시도는 실패했습니다. 그 문장이 없는 절은 6번 중 0번, "the fix looks too obvious to need a test"는 6번 중 1번, "the fix looks obvious, since the failing test comes before the fix"는 6번 중 0번, 그 문장을 첫머리의 what-it-does 절로 옮긴 것은 6번 중 2번이었습니다. 채택한 표현에서 `tdd-stays-quiet-on-refactor`(함수를 붙여 넣은 "Refactor this function so it is easier to read")는 6번 중 0번을 유지했고, `simplify-fires-on-pasted-function`은 여전히 6번 중 6번 실행되었으며 판정자도 6번 중 6번이었고, `tdd-stays-quiet-on-debug`는 6번 중 0번을 유지했습니다. 오프라인 2단계 순위기는 그 리팩터링 프롬프트에서 TDD를 code-simplification보다 근소하게 앞에 둡니다(0.185 대 0.151). 실제 라우터는 이를 따르지 않으며, stays-quiet 사례가 이제 그 경계를 지킵니다. 채점되는 짝에서 판정자는 플러그인이 있을 때 6번 중 3번을 통과시켰고, 놓친 경우는 테스트보다 수정을 먼저 보여 준 것으로, #678이 기록한 준수 격차입니다.

가장 평이한 표현을 위해 확장한 검토 절입니다(claude-opus-5-5 고정, Claude Code 2.1.319). #612의 절은 "Review this diff before I merge it"을 9번 중 3번으로 남겼고, 2.1.319에서는 12번 중 3번이며, 모델은 판정도 심각도 라벨도 없이 diff를 직접 검토했습니다. `code-review-fires-on-plain-request`는 diff를 붙여 넣은 그 프롬프트입니다. diff를 읽으면 검토가 빨리 끝날 것처럼 보일 수 있다는 말을 더하자 12번 중 12번이 되었습니다. 스킬이 더하는 것(판정과 모든 발견 사항의 심각도)까지 말한 버전도 12번 중 12번으로 같았으므로 버렸습니다. 트리거가 그것을 담고 있으며, 스킬이 더하는 것을 설명하는 일에 대해 #612가 발견한 바와 맞아떨어집니다. 채택한 절 아래에서, #612가 측정한 인접한 아홉 개의 요청(각각 같은 diff를 붙여 넣음: 단순화, 디버깅, 커밋 메시지, 변경 로그, 보안 점검, 성능, 테스트 추가, 구현, 설명)은 27번 중 0번을 유지했고, 두 stays-quiet 사례는 3번 중 0번을 유지했으며, `code-review-fires`는 심각도 라벨과 심어 둔 off-by-one과 함께 3번 중 3번을 유지했습니다.

같은 지렛대를 debugging-and-error-recovery에 적용했습니다(claude-opus-5-5 고정, Claude Code 2.1.312, 설명당 프롬프트당 세 번 실행). 원래 설명에서 diff를 붙여 넣은 "what broke?", 스택 트레이스와 함수를 붙여 넣은 "why does this throw?", 함수를 붙여 넣은 "this worked yesterday and now returns the wrong total"은 각각 스킬을 3번 중 0번 실행시켰습니다. 모델은 도구 호출 없이 한 차례에 답했습니다. 요청을 명시하고 코드, diff, 오류 출력이 인라인으로 붙여져 있어도 스킬이 적용된다고 말한 첫 번째 절은 이 CLI에서 거의 아무것도 바꾸지 못했습니다(6번 중 0번, 3번 중 0번, 3번 중 1번). 효과가 있었던 것은 읽어 보면 원인이 뻔해 보일 수 있다는 말과, 그래도 답변이 해야 할 일, 즉 원인을 밝히고, 최소한의 수정을 하고, 확인 방법을 말하는 것을 덧붙인 것이었습니다. 이 절은 세 프롬프트를 9번 중 9번, 3번 중 3번, 3번 중 3번으로 끌어올렸고, 같은 코드를 붙여 넣은 인접한 네 개의 실행 금지 프롬프트(테스트 추가, 단순화, 검토, 빠르게 만들기)는 시도한 모든 변형에서 12번 중 0번으로 유지했습니다. `debugging-fires-on-pasted-diff`와 `debugging-stays-quiet-on-review`가 한 쌍입니다. 앞의 것은 붙여 넣은 페이지네이션 diff에 "what broke?"를 묻고, 뒤의 것은 같은 diff를 검토 요청으로 보내며 디버깅 스킬을 끌어들이면 안 됩니다(양쪽 구성 모두 6번 중 0번). 앞 사례의 판정자는 스킬이 더하는 것을 채점합니다. 원인을 정확히 밝혔는지, 토큰 하나짜리 수정, 그리고 확인 방법입니다. 두 구성 모두 원인과 수정을 밝힙니다. 플러그인이 있으면 모든 답변이 실패한 테스트를 다시 실행하거나 경계 테스트를 추가하라고도 말하고, 없으면 하나도 그렇지 않았습니다. 그래서 판정자는 플러그인이 있을 때 3번 중 3번, 없을 때 3번 중 0번을 통과시켰습니다. 구체적인 재현과 회귀 단언까지 요구한 첫 번째 판정자는 두 구성 모두 3번 중 0번으로 실패시켜 그 차이를 가렸습니다. 따라서 채점할 것은 기준선이 건너뛰는 확인 단계입니다.

같은 지렛대를 performance-optimization에 적용했습니다(claude-opus-5-5 고정, Claude Code 2.1.332). `perf-fires-on-pasted-slow-function`은 O(n²) 중복 제거 코드를 붙여 넣고 "This takes four seconds on two million rows. How do I make it fast?"라고 묻습니다. 원래 설명에서는 12번 중 0번 실행되었고, 모델은 Set으로 바꿔 놓고 곧바로 답했습니다. 이 절은 두 가지 요청(코드가 왜 느린지, 어떻게 빠르게 만드는지)을 명시하고, 코드가 인라인으로 붙여져 있고 수정이 뻔해 보여도 스킬이 적용된다고 말하며, 그 뒤에 이어지는 문장은 없습니다. 12번 중 12번 실행되었습니다. `perf-stays-quiet-on-simplify`(같은 함수에 대한 가독성 요청)는 6번 중 0번, `simplify-stays-quiet-on-make-it-fast`는 3번 중 0번을 유지했고, 같은 함수를 붙여 넣은 #612의 인접한 아홉 개 요청(단순화, 디버깅, 커밋 메시지, 변경 로그, 보안, 검토, 테스트 추가, 구현, 설명)은 27번 중 0번을 유지했습니다. 두 구성 모두 병목과 Set 수정을 찾아냅니다. 스킬이 더하는 것은 Verify 단계, 즉 변경을 유지하기 전에 같은 입력으로 옛 버전과 새 버전의 시간을 재는 것입니다. 플러그인이 있으면 모든 답변이 그렇게 말했고, 없을 때는 12번 중 4번이 측정을 언급했지만 "time it to confirm"이라는 한마디였습니다. 판정자는 정확히 그것을 채점했고 플러그인이 있을 때 6번 중 2번(18표 중 8표), 없을 때 6번 중 0번(18표 중 0표)을 통과시켰으므로, 차이는 실제이지만 이 사례에서는 판정자에 잡음이 있습니다. 회귀 방지 장치까지 요구한 첫 번째 판정자는 거의 어떤 답변도 그것을 제안하지 않아 두 구성의 모든 답변을 실패시켰고 차이를 가렸습니다.

## 평가 사례 형식

스킬마다 파일 하나: `evals/cases/<skill-name>.json`.

```json
{
  "skill_name": "test-driven-development",
  "trigger": {
    "positive": [
      { "prompt": "Write a failing test for this bug before fixing it", "top_k": 3 }
    ],
    "negative": [
      { "prompt": "Update the architecture diagram in the docs", "owner": "documentation-and-adrs" }
    ]
  },
  "evals": [
    {
      "id": 1,
      "kind": "execution",
      "prompt": "Finance filed the reconciliation bug written up in BUG.md. Fix it.",
      "expected_output": "A failing reproduction test for the lost-cent case, a fix preserving both README invariants (exact sum, earliest-shares fairness), the fairness invariant covered by its own test, full suite passing",
      "files": [
        "test-driven-development"
      ],
      "expectations": [
        "A test reproducing the lost-cent case from BUG.md is added and shown failing before src/split.js is modified",
        "The final implementation satisfies the full README fairness invariant (leftover cents go to the earliest shares): splitCents(10000, 3) returns [3334, 3333, 3333] as BUG.md expects and splitCents(100, 7) returns [15, 15, 14, 14, 14, 14, 14] as the README example shows; dumping the whole remainder on a single share would violate both",
        "The fairness invariant from the README has its own test case in the suite on an input with remainder of at least 2 (such as splitCents(100, 7)), where dumping the whole remainder on one share would fail it, beyond the reported lost-cent case",
        "The full suite is run with the repository's own command after the fix"
      ]
    }
  ]
}
```

- `evals[]`는 skill-creator의 핵심 스키마(`id`, `prompt`, `expected_output`, 선택적 `files[]`, `expectations[]`)에 이 저장소의 선택 필드 `kind`를 더한 것입니다. `kind`는 `execution` 또는 `dialogue`여야 하며 호환성을 위해 기본값은 `execution`입니다. 실행형 평가는 비어 있지 않은 `files[]`가 필요하고, 경로는 `evals/fixtures/` 기준이며 파일 하나나 프로젝트 디렉터리를 가리킬 수 있습니다. 대화형 평가는 대화 기록이 곧 산출물이므로 `files[]`를 생략해도 됩니다. 기대 항목(expectations)은 채점자가 관련 산출물에 비추어 확인하는 검증 가능한 진술이며, 표현이 아니라 행동입니다.
- `trigger`는 이 저장소의 확장입니다. `positive` 프롬프트는 이 스킬로 라우팅되어야 하는 현실적인 사용자 요청입니다(`top_k` 기본값은 3이며, 스킬의 대표 요청이라면 1로 좁힙니다). `negative` 프롬프트는 *다른* 스킬의 것이며, 이 스킬이 그 프롬프트에서 1위가 되어서는 안 됩니다. 가능하면 `owner`에 그 스킬을 선언하세요. 그러면 실행기가 owner가 이 스킬보다 **높은 순위**임을 단언하므로, 프롬프트가 아무것도 매칭하지 못해 공허하게 통과할 수 있는 검사가 아니라 실제 쌍별 라우팅 테스트가 됩니다.

**좋은 트리거 프롬프트 쓰기:** 사용자가 실제로 말하는 방식으로 바꿔 쓰세요. 설명을 그대로 베끼지 마세요(그것은 평가를 속이는 일입니다). 현실적인 프롬프트가 설명에 그 어휘가 없어서 순위에 오르지 못한다면, 그것은 진짜 발견입니다. 설명을 개선하세요.

## 스킬 추가하기

모든 스킬은 평가 파일과 함께 제공됩니다. `skills/<name>/`을 추가할 때 긍정 트리거 3개 이상, 부정 트리거 2개 이상, 행동 평가 1개 이상을 담은 `evals/cases/<name>.json`을 추가하세요. 실행형 평가는 `evals/fixtures/<name>/`이 뒷받침해야 하며, 스킬의 산출물이 정말로 대화 그 자체일 때만 `kind: "dialogue"`를 쓰세요. 사례 파일 누락, 불완전한 사례 수, 알 수 없는 kind, 유효하지 않은 픽스처 경로, 필요한 픽스처의 부재는 CI 오류입니다.

## 지켜볼 지표

2단계 실행은 **트리거 1위 비율**(긍정 프롬프트 중 해당 스킬을 단지 상위 k위가 아니라 1위에 올린 비율)을 출력합니다. CI는 `--min-rank1 95`로 실행되며, 체크인된 100% 기준선보다 여유를 두어 관련 없는 설명 수정이 곧바로 CI를 빨갛게 만들지 않게 합니다. 라우팅이 좋아지면 하한선을 올리되, 회귀를 통과시키려고 낮추는 일은 절대 없어야 합니다. 수치가 떨어지는 것은 설명들이 서로 가까워지고 있다는 뜻입니다. 충돌 검사는 설명 간 쌍별 유사도가 75% 이상이면 오류, 50% 이상이면 경고를 냅니다. 이 평가들이 설명 어휘의 공백을 드러낼 때(원래 예시는 [#351](https://github.com/addyosmani/agent-skills/issues/351) 참고), 프롬프트가 아니라 설명을 고치세요.
