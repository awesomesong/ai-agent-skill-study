Title: <skill or symptom>: <one-line observable> (<harness>)

- [x] 기존 이슈를 검색했고 중복이 아닙니다 (검색어: <query terms>; 가장 가까운 이슈: <#n title, 또는 "none">)

## 누가 이 보고서를 제출합니까? (필수)

<이 세션의 모델과 하니스>가 <파트너가 불리기를 원하는 이름, 또는 "내 사람
파트너">를 대신해 제출합니다. 파트너가 요청한 내용: "<진단이나 이슈로 이어진 이
세션에서의 요청, 민감 정보 제거>"

## 사람이 작성한 요약 (필수, 200단어 이하)

<무엇이 잘못되었고 무엇이 되어야 했는지에 대한 파트너 본인의 말을, 쓴 그대로
붙여 넣습니다. 파트너에게 요청하십시오. 여기에 자리표시자가 남아 있으면 이슈를
제출할 준비가 되지 않은 것입니다. 길면 말을 직접 고치지 말고 줄여 달라고
요청하십시오.>

## 환경 (필수)

| 항목 | 값 | 출처 / 뒷받침하는 증거 |
|-------|-------|-------------------------------|
| Superpowers 버전 | <version> (<sha 또는 "not a checkout">) | <historical evidence / unverified snapshot / current observation / unknown>; <location> |
| 하니스 (Claude Code, Cursor 등) | <harness> | <label>; <location> |
| 하니스 버전 | <version> | <label>; <location> |
| 사용한 모델 + 버전 | <model ids seen> | <label>; <location> |
| 설치된 모든 플러그인 | <list> | <label>; <location> |
| OS + 셸 | <os version>, <shell> | <label>; <location> |

## Superpowers 문제입니까, 플랫폼 문제입니까?

- [ ] Superpowers를 설치하지 않으면 이 문제가 발생하지 않음을 확인했습니다

Superpowers 없이는 이 문제가 재현되지 않음을 어떻게 확인했는지:
<"시도하지 않음", 또는 파트너가 superpowers 없이 실행한 것과 그 결과(전사본
경로가 있으면 함께). 문제가 재발하지 않았음을 전사본이 보여 줄 때만 위
체크박스에 표시합니다.>

관여했다는 증거는 아래에 있으며, 그것이 원인을 입증하지는 않습니다.

## 무슨 일이 있었습니까?

<문제 진술, 그다음 분류 판정. `path:line` 인용은 `transcript line <n>`으로
바꿔 씁니다.>

## 재현 단계

1. <첫 번째 사람 프롬프트, 민감 정보 제거>
2. <문제로 이어진 턴들, 한 줄에 하나씩>
3. <관찰된 현상>

## 기대 동작

<문제 진술에서>

## 실제 동작

<분류 판정에서>

## 디버그 로그 또는 대화 전사본

세션 ID: <ids>. 전달된 로컬 아카이브: <path, redaction level <level>
| none built>. 첨부 번들: <no claim; 승인 후에만 첨부>.
진단 보고서에 따른 Superpowers 관여: <possible | likely>, 증거는
<transcript lines>에 있습니다. 이 보고서는 수정안을 제안하지 않습니다.

---
`diagnosing-superpowers` 스킬로 제출했습니다. 제출한 모델과 하니스는 "누가
제출합니까"에, 진단된 세션의 모델, 하니스, 버전, 플러그인은 환경 표에 있습니다.
