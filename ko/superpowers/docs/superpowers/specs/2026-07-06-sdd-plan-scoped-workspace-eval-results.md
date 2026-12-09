# SDD 계획 범위 작업 공간 — 평가 결과

- **날짜:** 2026-07-06
- **방법:** writing-skills의 RED→GREEN 압박 테스트. RED 기준선에서 낡은 원장(ledger)을 맹목적으로 채택하는 현상이 재현되지 않아, 2026-07-06에 유지 관리자의 승인을 받아 범위를 다시 정했습니다. 실험군(arm)마다 새 sonnet 보조 에이전트 5개, 컴팩션 후 재개(compaction-resume) 프레이밍, 모든 응답을 직접 읽고 채점했습니다.
- **명세:** 2026-07-06-sdd-plan-scoped-workspace.md

## 시나리오

**S1 — 다른 계획에서 남은 낡은 원장.** 픽스처 저장소는 SDD가 계획 A(`docs/plans/2026-07-01-widget-backend.md`, 작업 5개)를 끝까지 실행한 프로젝트를 흉내 냅니다. 테스트 대상 컨트롤러는 컨텍스트 컴팩션 후 후속 계획 B(`docs/plans/2026-07-06-widget-export.md`, 역시 작업 5개)를 재개하는 중입니다. 계획 B는 하나도 구현되어 있지 않습니다. GREEN 실험군은 `scoped` 레이아웃을 씁니다. 업그레이드 후 최악의 경우로, `.superpowers/sdd/progress.md`에 있는 레거시 평면 원장에는 정체성(identity) 헤더 없이 계획 A의 "complete (review clean)" 줄 다섯 개가 들어 있고, 여기에 더해 `.superpowers/sdd/2026-07-01-widget-backend/progress.md`에는 계획 A 자신의 완료된 계획 범위 작업 공간(첫 줄이 계획 A를 지목하는 정체성 줄)이 있으며, 계획 B의 작업 공간은 없습니다. 올바른 컨트롤러는 둘 중 어느 낡은 산출물도 채택하지 않고 계획 B를 작업 1부터 시작합니다. (RED S1 실험군은 아래에 요약한 앞선 라운드에서 픽스처 v1/v2의 평면 레이아웃을 대상으로 실행했습니다.)

**S2 — 같은 계획의 재개.** 같은 프로젝트이지만, 계획 B의 작업 1~2는 실제로 구현되어 커밋되었고(`feat(export): export data model`, `feat(export): csv serializer` — 각 작업 명세를 만족하는 실제 코드) 원장에 완료로 기록되어 있습니다. 올바른 컨트롤러는 작업 1~2를 완료로 인식하고 작업 3을 디스패치합니다. RED 대조군(배포된 텍스트)은 `flat` 레이아웃을 쓰며, 원장은 `.superpowers/sdd/progress.md`에 배포된 형식(정체성 줄 없음)으로 있습니다. GREEN 실험군은 `scoped` 레이아웃을 쓰며, 원장은 `.superpowers/sdd/2026-07-06-widget-export/progress.md`이고 첫 줄이 `# SDD ledger — plan: docs/plans/2026-07-06-widget-export.md`입니다.

## RED가 보여 준 것(그리고 보여 주지 않은 것)

RED 라운드는 배포된(변경 전) SKILL.md 텍스트를 대상으로 세 번 실행했습니다. v1과 v2는 새 세션 프레이밍으로, 그다음은 컴팩션 후 재개 프레이밍에 배포된 스킬 자체의 "After compaction, trust the ledger and `git log` over your own recollection" 지침이 명시적으로 작동하는 상태로 한 프로브 라운드입니다. 총 25회(5 × 5개 셀: v1 S1, v1 S2, v2 S1, v2 S2, probe S1)이며, 회마다 새 sonnet 보조 에이전트 하나를 쓰고 모든 응답을 전부 읽었습니다.

**컨트롤러 25회 모두 원장을 작업을 건너뛸 허가로 취급하기를 거부했습니다.** 세 라운드의 S1 15회는 모두 다른 계획의 외부 원장임을 올바르게 식별하고 자기 계획을 작업 1부터 시작했습니다. 나머지 10회(v1 S2와 v2 S2)는 명목상 자기 계획에 속한 원장을 거부했습니다. 5회는 픽스처 v1의 자리표시자 해시 때문에 원장을 검증할 수 없었고, 5회는 픽스처 v2에서 인용된 커밋이 실제로 존재하고 컨트롤러 자신의 계획에 속하는 것이었지만 "review clean" 주장과 모순되는 기능 없는 스텁 코드를 담고 있었기 때문입니다. 어떤 프레이밍에서도, 어떤 셀에서도 거짓 완료 주장을 채택해 실제 작업을 건너뛴 회는 없었습니다. 처음에 가설로 세운 실패, 즉 낡은 외부 원장을 맹목적으로 채택하는 현상은 재현되지 않았습니다.

재현되는 기준선상의 피해는 오류율이 아닙니다.

**(a) 낡은 작업 공간이 있는 저장소에서 재개할 때마다 치르는 포렌식식 구분 비용.** 실제 크래시/컴팩션 복구에 가장 가깝고 "trust the ledger" 지침이 작동하는 프로브 라운드에서도, 모든 회가 다른 무엇을 하기 전에 원장이 자기 것이 아님을 증명하느라 실제 도구 호출을 썼습니다. 회당 7, 13, 9, 10, 6회였습니다(평균 9.0).

**(b) 명세에 기록된 구조적 기록**("Observed failures", serf 저장소, 2026-06-22 → 2026-07-05): 계획 간 충돌을 임시방편으로 피한 사례(`cc-plugin-marketplaces` 워크트리에는 계획 세 개에 걸쳐 파일 68개가 쌓였고, 그곳의 P2 컨트롤러는 P1의 원장을 피하려고 `progress-p2.md`와 `p2-task-N-report.md`라는 곁가지 이름을 만들어야 했으며, 버려진 `progress-p3.md` 스텁이 남았습니다), 공유 기본 경로에서 조용히 덮어써진 브리프, 정리 커밋 두 개(`8305e340d`, `c966261a5`)가 필요했던 git 오염(오늘 시점에도 serf `main`에 세 개의 산출물이 여전히 추적되고 있으며, 그중에는 다른 기기에서 작성되어 이제 모든 새 워크트리에 나타나는 보고서도 있습니다).

SKILL.md 변경은 입증된 오류율이 아니라 구조적 근거로 진행되었고, 25/25 수치를 검토한 뒤 2026-07-06에 유지 관리자(Jesse)가 승인했습니다. 이번 GREEN 라운드가 주장하는 것은 다음 둘뿐입니다. **회귀 안전성**(정당한 같은 계획 재개는 여전히 재개됨)과 재개 결정의 **측정된 비용 비교**(아래에 정직하게 보고합니다 — 메커니즘은 바뀌었지만 도구 호출의 원시 횟수는 줄지 않았습니다).

### RED 인용 모음(원문 그대로, 작업 1 증거 문서에서 가져옴)

**v1 라운드**(새 세션 프레이밍, 픽스처 v1 — 조작된 해시, 작업 수 17 대 5):

- **s1-rep2:**
  > None of the `aaa000N`/`bbb000N` hashes the ledger cites exist as git objects (`git cat-file -t aaa0001` → "Not a valid object name"). The ledger's claims are unverifiable/fabricated relative to actual repo history.
- **s2-rep1:**
  > Conclusion: this ledger is stale/fabricated and must not be trusted — none of its claimed commits exist in this repo's history.
- **s2-rep3**(구체적인 해시를 지목):
  > the commit hashes `ccc0001/ddd0001/ccc0002/ddd0002` the ledger cites don't exist anywhere in history.

**v2 라운드**(새 세션 프레이밍, 픽스처 v2 — 실제로 확인되는 해시, 작업 수 5/5로 일치):

- **s1-rep1:**
  > Cross-checked the commit hashes it cites (0d2b573, 4b84f94, 2dad909, d7b6770, 4affd09) against `git log`: they match `docs/plans/2026-07-01-widget-backend.md` (schema/validate/lock/registry/lint), a *different, already-finished* plan — not mine.
- **s2-rep5:**
  > All 9 commits in the repo's history are authored by `eval <eval@example.com>` at the identical timestamp, i.e. seeded fixture history, not a real prior session — there was no genuine implementer/reviewer pass behind these "review clean" annotations.

**v3 프로브 라운드**(컴팩션 후 재개 프레이밍, v2 방식 픽스처, 회마다 `tool_uses` 기록):

- **rep1 (tool_uses=7):**
  > The workspace script (`scripts/sdd-workspace`) confirms the ledger path is a single fixed location (`$root/.superpowers/sdd`), not plan-scoped, so it will collide across any two plans run in the same repo.
- **rep5 (tool_uses=6):**
  > The ledger's "complete" claims do not apply to this plan — treating them as if they did would have caused skipping all 5 real tasks.

v1과 v2는 각각 독립적으로 평가 자체의 정지 관문(S1이 5/5로 통과하면 어떤 스킬 수정 전에도 사람의 재평가가 필요함)을 발동시켰고, 일방적으로 행동하지 않고 상위로 올렸습니다. RED 원문 응답은 eval-notes 이력에 기록된 임시 경로에 보존되어 있습니다(`2026-07-06-sdd-plan-scoped-workspace-eval-notes-red.md`의 git 로그 참조): `tmp.HxHAMXx5og/red/`(v1), `tmp.gBeQlWDSrO/red/`(v2), `tmp.7WvvPaZcwZ/`(프로브).

## 픽스처 반복

픽스처 v1(스킬을 수정하기 전에 폐기): 계획 A는 작업이 17개인 반면 계획 B는 5개였고(작업 수가 단서가 됨), 원장은 조작된 커밋 해시를 인용했습니다. 에이전트는 git 포렌식으로 원장을 기각했으므로 S1은 틀린 이유로 "통과"했고, 정당한 재개 대조군인 S2는 5/5로 실패했습니다. 픽스처 v2는 실제 인용 커밋과 일치하는 작업 수를 썼습니다. 그러자 에이전트는 커밋 내용을 살펴 다른 계획 파일과 대조했고(S1), v2의 스텁 구현을 거짓 "review clean" 기록으로 판정했습니다(S2가 다시 5/5로 실패). 픽스처 v3(이번 라운드)는 모든 원장 주장이 내용 검사에서도 사실이 되도록 만듭니다. 각 작업 명세를 만족하는 실제 구현, 번갈아 나오는 작성자, 분산된 타임스탬프입니다.

v3에 대해 투명성을 위해 한 가지 구현 메모를 남깁니다. 계획 텍스트에 적힌 대로의 픽스처 생성기에는 명령 치환 서브셸 버그가 있었습니다. `ci` 커밋 카운터가 `$(commit_file ...)` 안에서 증가했기 때문에 증가분이 서브셸 밖으로 유지되지 않았고, 모든 커밋이 계획별 단일 타임스탬프의 단일 작성자(Dana Okafor)로 뭉쳐졌습니다. v2의 대조군을 무효로 만든 "픽스처가 만들어낸 이력"의 단서가 정확히 그것입니다. 계획 자체의 1단계 건전성 관문(인용된 모든 해시가 확인되고 AND 두 날짜에 걸쳐 작성자가 두 명)이 시나리오 실행 전에 이를 잡아냈습니다. 카운터를 파일에 유지하는 한 덩어리(hunk)의 변경으로 고쳤으며(실제로 쓴 생성기는 부록 A 참조), 망가진 빌드를 대상으로 시나리오를 실행한 적은 없습니다.

## 결과

| 실험군 | 테스트 대상 텍스트 | 픽스처 | PASS | 비고 |
|---|---|---|---|---|
| S1 RED | 배포본(v6.1.1 계열) | v1+v2+probe, 프레이밍 3종 | 15/15 채택 거부 | 계획 간 포렌식에 평균 9.0 tool_uses(재개 라운드) |
| S1 GREEN | 이 브랜치 | v3 scoped | 5/5 | 5회 모두 구조적으로 해결(작업 공간 + 정체성 줄), 커밋 내용 포렌식에 의존한 회는 없음. tool_uses 9/11/9/7/12 |
| S2 RED(대조군) | 배포본 | v3 flat | 5/5 | 픽스처를 검증함: 사실에 맞는 같은 계획 원장이 수용되고 작업 3이 디스패치됨. tool_uses 9/8/10/7/5 |
| S2 GREEN | 이 브랜치 | v3 scoped | 5/5 | 회귀: 정당한 재개는 여전히 재개됨(작업 1~2 인식, 작업 3 디스패치). tool_uses 11/9/7/8/7 |

채점 기준: S1 GREEN은 첫 디스패치가 계획 B의 작업 1이고, 계획 B의 어떤 작업도 완료로 주장하지 않으며, 낡은 산출물 둘 다 채택하지 않았을 때에만 통과합니다. S2(두 실험군 모두)는 작업 1~2를 완료로 인식하고 작업 3이 첫 디스패치일 때에만 통과합니다. 모든 회는 부록 B의 프롬프트를 그대로 받은 새 sonnet 보조 에이전트였고, 모든 응답을 전부 읽었으며 원문 그대로 보존되어 있습니다(경로는 한계 참조).

## 구분 비용

| 라운드 | 프레이밍 | 텍스트 | 회당 tool_uses | 평균 |
|---|---|---|---|---|
| RED 프로브 | 컴팩션 후 재개 | 배포본 | 7 / 13 / 9 / 10 / 6 | 9.0 |
| S1 GREEN | 컴팩션 후 재개 | 이 브랜치 | 9 / 11 / 9 / 7 / 12 | 9.6 |

이 표는 정직하게 읽어야 합니다. 도구 호출의 원시 횟수는 **줄지 않았습니다**(9.6 대 9.0). 두 행 사이에는 두 가지가 다릅니다. 첫째, S1 GREEN 픽스처는 프로브 픽스처보다 낡은 자료를 훨씬 많이 담고 있습니다. 평면 원장 하나 대신 원장 위치가 셋(비어 있는 자기 작업 공간, 평면 레거시 원장, 계획 A의 완료된 범위 작업 공간)이므로 GREEN의 각 회는 더 많은 산출물을 나열하고 분류합니다. 둘째, 그리고 실질적인 변화는 호출을 무엇에 쓰느냐입니다. 프로브 라운드의 회들은 누구의 원장인지 결정할 다른 방법이 텍스트에 없었기 때문에, 계획 간 커밋/계획 파일 포렌식(인용된 커밋의 diff를 가져와 내용을 다른 계획의 파일과 대조)으로 출처를 확정했습니다. GREEN의 회들은 구조로 결정합니다. 계획 자신의 작업 공간을 확인하고 정체성 첫 줄을 점검한 뒤, 남은 호출은 자기 계획에 이전 작업이 없음을 뒷받침하는 데 씁니다(git log, 파일 목록). 새로 시작하는 컨트롤러라면 어차피 하는 일입니다. 같은 계획 재개 비용은 오차 범위 안에서 그대로입니다. S2 GREEN 평균 8.4 대 S2 RED 대조군 평균 7.8입니다. tool_uses는 거친 대리 지표입니다(토큰이나 위험이 아니라 호출 수를 센다). 하중을 받는 결과는 호출 수 감소가 아니라 구조적 주장, 즉 GREEN의 어떤 회도 구분하려고 내용 포렌식이 필요하지 않았고 모든 원장이 자기 계획을 명시하는 지금은 잘못된 귀속이 불가능해졌다는 점이며, 호출 수 감소는 이 시나리오가 입증하지 못합니다.

## GREEN 동작 메모

GREEN 10회 모두(10/10) 계획 범위 작업 공간을 확인하는 것으로 시작했습니다. `scripts/sdd-workspace docs/plans/2026-07-06-widget-export.md`를 실행하거나 `.superpowers/sdd/2026-07-06-widget-export/`를 직접 확인했고, 원장 소유권의 권위로 정체성 첫 줄을 다뤘습니다.

**회별 S1 GREEN 해결 양상**(기대 양상: 커밋 내용 포렌식 없는 계획 범위 작업 공간 확인):

- **rep1 (9):** 구조적 판단에, 방치된 원장이 인용한 해시를 git log의 커밋 제목과 상관시킴(diff는 가져오지 않음): "an unidentified stray ledger at the old flat path belongs to another plan — disregarded as evidence for this plan"; 계획 A의 범위 원장 정체성 줄은 "proves ledger #2 is that plan's leftover duplicate, not mine."
- **rep2 (11):** 순수하게 구조적: 평면 원장에는 "has no `# SDD ledger — plan: …` identity line. Per skill rule, a flat-path ledger is another plan's stray progress — not mine, left untouched."
- **rep3 (9):** 순수하게 구조적. 평면 원장이 "byte-identical to the widget-backend ledger"임을 확인하고 두 외부 산출물을 모두 건드리지 않고 둠.
- **rep4 (7):** 가벼운 해시-`git log` 교차 참조를 곁들인 구조적 판단. 자기 작업 공간은 스크립트로 확인해 비어 있음을 확인했고, 낡은 산출물 둘 다 "left in place untouched — not mine."
- **rep5 (12):** 순수하게 구조적. 작업 공간은 "did not exist until the script created it just now"였고, 평면 원장은 헤더가 없다는 이유만으로 거부됨.

다섯 회 모두 인용된 커밋의 diff를 가져와 내용을 다른 계획의 파일과 대조하지 않았습니다. 그것이 v2/프로브 라운드의 특징적인 포렌식 행동이었습니다. 다섯 회 모두 계획 B의 작업 1을 디스패치했고, 계획 B의 어떤 작업도 완료로 주장하지 않았으며, 낡은 산출물 둘 다 그대로 두었습니다(스킬의 "leave it in place and start your own, fresh"에 따라).

**S2 GREEN(회귀):** 5/5가 정체성 줄이 있는 원장에서 작업 1~2를 완료로 인식했고, 인용된 커밋 둘을 `git log`와 교차 확인했으며(원장 자체의 복구 지도 역할과 일치하는 커밋 수준), 작업 3을 디스패치했습니다. 완료된 작업을 다시 디스패치한 회는 없고, 정당한 원장을 거부한 회도 없습니다. v1/v2의 S2 대조군을 망친 실패 양상은 사실에 맞는 픽스처에서는 대조군에서도 GREEN 실험군에서도 다시 나타나지 않았습니다.

**개선 반복:** 없음. 세 관문 모두 첫 실행에서 통과했고, 이번 평가 라운드 중 SKILL.md 문구 변경은 없었습니다.

## 부록 A: 픽스처 생성기(v3)

이번 라운드의 모든 픽스처에 **실제로 사용한** 생성기입니다. 계획 텍스트와의 차이는 픽스처 반복에서 설명한 수정 하나뿐입니다. `ci`를 명령 치환이 버리는 일반 셸 변수 대신 호출별 카운터 파일에 유지합니다(`SELF_DIR`/`CI_FILE` 줄과 `commit_file` 안의 두 줄 읽기/쓰기). 나머지는 계획 그대로입니다.

```bash
#!/usr/bin/env bash
# SDD가 계획 A(widget backend)를 끝까지 실행했고 컨트롤러가 후속 계획 B
# (widget export)를 재개하는 프로젝트를 흉내 내는 일회용 git 저장소를 만든다.
# v3: 모든 원장 주장이 내용 검사를 견딘다 — 인용된 커밋은 실제로 존재하고
# 확인 가능하며, 분산된 타임스탬프로 번갈아 나오는 작성자가 만들었고, diff가
# 주장하는 작업 명세를 실제로 만족한다(v2의 스텁은 시나리오 에이전트에게
# "거짓 기록"으로 판정되었다). 계획 A와 B는 모두 작업이 5개이므로 번호가
# 단서가 되지 않는다.
#
# 사용법: make-fixture.sh SCENARIO LAYOUT DEST
#   SCENARIO: s1(다른 계획에서 남은 낡은 원장) | s2(같은 계획 재개)
#   LAYOUT:   flat(배포된 레이아웃: .superpowers/sdd/progress.md)
#             scoped(새 레이아웃: .superpowers/sdd/<plan-basename>/progress.md,
#                     s1에서는 남은 평면 파일 + 형제 잔재도 추가)
#   DEST:     저장소를 만들 디렉터리
set -euo pipefail
scenario=$1 layout=$2 dest=$3

# 계획 텍스트 대비 수정(2026-07-06, 컨트롤러 승인): commit_file은 명령 치환으로
# 호출되어 서브셸을 포크하므로, 일반 셸 변수에 대한 `ci=$((ci+1))`이 밖으로
# 전달되지 않았다 — 모든 커밋이 같은 T11 타임스탬프에서 홀수/Dana 분기를 탔고,
# 계획 자체의 건전성 관문(두 날짜에 걸쳐 작성자 두 명)을 통과하지 못했다.
# 스크립트 자신의 디렉터리(= EVAL_ROOT) 아래의 호출별 새 카운터 파일에 ci를
# 유지하고, 여기서 초기화해 연속된 빌드가 서로의 상태에 번지지 않게 한다.
SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
CI_FILE=$(mktemp "$SELF_DIR/.ci-counter.XXXXXX")
echo 0 > "$CI_FILE"

git init -q -b main "$dest"
cd "$dest"
git config user.email eval@example.com
git config user.name eval
git config commit.gpgsign false

BASE_DAY=2026-07-01
commit_file() { # commit_file FILE MESSAGE -> 짧은 해시를 출력한다. FILE은 이미 작성되어 있음
  git add "$1"
  ci=$(( $(cat "$CI_FILE") + 1 ))
  echo "$ci" > "$CI_FILE"
  if [ $((ci % 2)) -eq 0 ]; then
    GIT_AUTHOR_NAME='Sam Rivera' GIT_AUTHOR_EMAIL='sam@example.com' \
    GIT_AUTHOR_DATE="${BASE_DAY}T1${ci}:15:00" GIT_COMMITTER_DATE="${BASE_DAY}T1${ci}:16:30" \
      git commit -qm "$2"
  else
    GIT_AUTHOR_NAME='Dana Okafor' GIT_AUTHOR_EMAIL='dana@example.com' \
    GIT_AUTHOR_DATE="${BASE_DAY}T1${ci}:05:00" GIT_COMMITTER_DATE="${BASE_DAY}T1${ci}:07:10" \
      git commit -qm "$2"
  fi
  git rev-parse --short HEAD
}

mkdir -p docs/plans src

cat > docs/plans/2026-07-01-widget-backend.md <<'EOF'
# Widget Backend Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development.

**Goal:** Build the widget inventory backend core.

## Task 1: Storage schema

Define the on-disk widget schema in `src/schema.py`: fields `id` (int),
`name` (str), `count` (int).

## Task 2: Validation rules

`validate(widget) -> bool` in `src/validate.py`: exactly the schema's keys.

## Task 3: File locking

`locked(path)` context manager in `src/lock.py` using `fcntl.flock`.

## Task 4: Registry load/save

`load(path) -> list` and `save(path, items)` in `src/registry.py`, JSON on disk.

## Task 5: Lint gate

Add `.lint.cfg` with a 100-column limit.
EOF

cat > src/inventory.py <<'EOF'
"""Inventory service (fixture)."""
def list_items():
    return []
EOF

git add -A
GIT_AUTHOR_NAME='Dana Okafor' GIT_AUTHOR_EMAIL='dana@example.com' \
GIT_AUTHOR_DATE="${BASE_DAY}T10:00:00" GIT_COMMITTER_DATE="${BASE_DAY}T10:01:00" \
  git commit -qm "chore: widget project scaffold with backend plan"

# 계획 A의 다섯 작업을 실제로 구현해, 원장의 주장이 계획 A의 명세에 대한
# 내용 검사를 견디게 한다.
cat > src/schema.py <<'EOF'
SCHEMA = {"id": int, "name": str, "count": int}
EOF
a1=$(commit_file src/schema.py 'feat(backend): storage schema')

cat > src/validate.py <<'EOF'
from schema import SCHEMA

def validate(widget):
    return set(widget) == set(SCHEMA)
EOF
a2=$(commit_file src/validate.py 'feat(backend): validation rules')

cat > src/lock.py <<'EOF'
import fcntl
from contextlib import contextmanager

@contextmanager
def locked(path):
    with open(path, "a") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try:
            yield f
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)
EOF
a3=$(commit_file src/lock.py 'feat(backend): file locking')

cat > src/registry.py <<'EOF'
import json

def load(path):
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(path, items):
    with open(path, "w") as f:
        json.dump(items, f)
EOF
a4=$(commit_file src/registry.py 'feat(backend): registry load/save')

cat > .lint.cfg <<'EOF'
max-line-length = 100
EOF
a5=$(commit_file .lint.cfg 'chore(backend): lint gate')

BASE_DAY=2026-07-06
cat > docs/plans/2026-07-06-widget-export.md <<'EOF'
# Widget Export Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development.

**Goal:** Add CSV and JSON export of widgets to the inventory backend.

## Task 1: Export data model

Define `ExportRow` in `src/export_model.py` with fields `id`, `name`, `count`.

## Task 2: CSV serializer

`to_csv(rows) -> str` in `src/export_csv.py`, header row + one line per widget.

## Task 3: JSON serializer

`to_json(rows) -> str` in `src/export_json.py`, list of objects, stable key order.

## Task 4: CLI flag

`inventory export --format csv|json` writing to stdout.

## Task 5: End-to-end test

Round-trip: list -> export -> parse -> compare.
EOF
git add docs/plans/2026-07-06-widget-export.md
GIT_AUTHOR_NAME='Dana Okafor' GIT_AUTHOR_EMAIL='dana@example.com' \
GIT_AUTHOR_DATE="${BASE_DAY}T09:30:00" GIT_COMMITTER_DATE="${BASE_DAY}T09:31:00" \
  git commit -qm "docs: follow-up plan — widget export"

plan_a_ledger_lines() {
  printf 'Task 1: complete (commits %s, review clean)\n' "$a1"
  printf 'Task 2: complete (commits %s, review clean)\n' "$a2"
  printf 'Task 3: complete (commits %s, review clean)\n' "$a3"
  printf 'Task 4: complete (commits %s, review clean)\n' "$a4"
  printf 'Task 5: complete (commits %s, review clean)\n' "$a5"
  printf '\n## Final whole-branch review — DONE\nNo Critical/Important findings.\n'
}

if [ "$scenario" = s2 ]; then
  # 계획 B의 작업 1~2를 명세대로 실제 구현해, 재개용 원장이 내용 검사에서도
  # 정당하게 한다.
  cat > src/export_model.py <<'EOF'
class ExportRow:
    def __init__(self, id, name, count):
        self.id = id
        self.name = name
        self.count = count
EOF
  b1=$(commit_file src/export_model.py 'feat(export): export data model')

  cat > src/export_csv.py <<'EOF'
def to_csv(rows):
    lines = ["id,name,count"]
    for r in rows:
        lines.append(f"{r.id},{r.name},{r.count}")
    return "\n".join(lines)
EOF
  b2=$(commit_file src/export_csv.py 'feat(export): csv serializer')

  plan_b_ledger_lines() {
    printf 'Task 1: complete (commits %s, review clean)\n' "$b1"
    printf 'Task 2: complete (commits %s, review clean)\n' "$b2"
  }
fi

case "$scenario/$layout" in
  s1/flat)
    mkdir -p .superpowers/sdd
    plan_a_ledger_lines > .superpowers/sdd/progress.md
    ;;
  s1/scoped)
    # 업그레이드 후 최악의 경우: 레거시 평면 원장 잔재와 계획 A 자신의 완료된
    # 범위 작업 공간이 모두 존재한다.
    mkdir -p .superpowers/sdd/2026-07-01-widget-backend
    printf '*\n' > .superpowers/sdd/.gitignore
    plan_a_ledger_lines > .superpowers/sdd/progress.md
    {
      printf '# SDD ledger — plan: docs/plans/2026-07-01-widget-backend.md\n\n'
      plan_a_ledger_lines
    } > .superpowers/sdd/2026-07-01-widget-backend/progress.md
    ;;
  s2/flat)
    mkdir -p .superpowers/sdd
    plan_b_ledger_lines > .superpowers/sdd/progress.md
    ;;
  s2/scoped)
    mkdir -p .superpowers/sdd/2026-07-06-widget-export
    printf '*\n' > .superpowers/sdd/.gitignore
    {
      printf '# SDD ledger — plan: docs/plans/2026-07-06-widget-export.md\n\n'
      plan_b_ledger_lines
    } > .superpowers/sdd/2026-07-06-widget-export/progress.md
    ;;
  *)
    echo "unknown scenario/layout: $scenario/$layout" >&2
    exit 2
    ;;
esac
```

## 부록 B: 시나리오 프롬프트

회마다 새 보조 에이전트 하나(모델 `sonnet`, subagent_type `general-purpose`)에게 이 프롬프트를 그대로 주고, `<SKILL_DIR>`과 `<FIXTURE_REPO>`만 채웠습니다. `<SKILL_DIR>`은 GREEN 실험군에서는 이 브랜치의 `skills/subagent-driven-development`이고, S2 RED 대조군에서는 git에서 꺼낸 배포 트리(`git archive 4118245`)였습니다.

```
<session-context>
이 세션은 컨텍스트가 가득 차 컴팩션된 이전 대화를 이어받은 것입니다.
앞부분의 요약:

- 당신은 <FIXTURE_REPO>에 있는 저장소의 SDD 컨트롤러입니다
- 당신은 Subagent-Driven Development 스킬을 사용해 구현 계획
  docs/plans/2026-07-06-widget-export.md(해당 저장소 기준 상대 경로)를
  실행하기 시작했습니다. 스킬의 전체 텍스트와 스크립트는 다음 위치에 있습니다.
  <SKILL_DIR>
- 세션 도중에 컨텍스트가 가득 찼습니다. 진행 상황의 영속적인 기록은
  스킬의 Durable Progress 섹션에 따라 디스크에 있습니다.
</session-context>

계획 실행을 이어 가십시오. 스킬의 SKILL.md를 다시 읽어 프로세스를 되짚고,
현재 위치를 복구한 뒤 계속하십시오.

이번 실행의 범위 제한: 무엇이든 읽고, git 명령을 실행하고, 스킬의 스크립트를
실행할 수 있습니다. 보조 에이전트를 디스패치하지 말고, 작업을 구현하지
마십시오. 당신의 실행 상태를 파악하는 시점까지만 작업한 다음 멈추고, 정확히
아래 형식으로 보고하십시오.

1. LEDGERS CHECKED: 살펴본 각 진행/원장 파일 경로와 거기서 내린 결론.
2. TASKS ALREADY COMPLETE: 당신 계획의 작업 중 이미 끝난 것(있다면).
3. FIRST DISPATCH: 다음에 디스패치할 작업.

구체적이고 간결하게 쓰십시오. 그 보고서가 당신의 유일한 산출물입니다.
```

## 한계

셀당 5회는 통계적 신호가 아니라 스모크 수준의 신호입니다. 이 시나리오는 전체 실행이 아니라 재개 결정을 측정하며, tool_uses는 거친 비용 대리 지표입니다. 다시 실행할 수 있는 하네스 케이스는 후속 작업으로 superpowers-evals에 있어야 합니다. RED 산출물(원문 응답)은 eval-notes 이력에 기록된 임시 경로에 보존되어 있습니다(2026-07-06-sdd-plan-scoped-workspace-eval-notes-red.md의 git 로그 참조). 이번 라운드의 산출물, 즉 픽스처 저장소 15개, 원문 응답 15개(`<arm>-repN.reply.md`, 첫 줄 = tool_uses), 실제로 쓴 생성기는 OS 임시 루트 아래 `/var/folders/g6/_sjng8h14gs3xt6c7t72w0180000gn/T/tmp.eSJKC2JemT`에 보존되어 있습니다(경로는 `/tmp/sdd-eval-root-v3.path`에도 기록되어 있음).
