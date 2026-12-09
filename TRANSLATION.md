# 한글 번역 작업 방법

세 프로젝트의 Markdown 439개를 단계별로 번역한다. 진행 상황은 [index.html의 한글 번역 진행](index.html#translation)과 [translation-plan.json](translation-plan.json)에서 본다. 번역본은 [ko.html](ko.html)에서 읽는다.

## 폴더

| 경로 | 내용 |
| --- | --- |
| `.sources/<프로젝트>/` | 조사한 커밋의 영어 원문 Markdown 439개 |
| `ko/<프로젝트>/` | 번역본. 원문과 같은 경로. 단 `CLAUDE.md`·`AGENTS.md`·`GEMINI.md`는 에이전트가 이 프로젝트의 지침으로 자동으로 읽지 않도록 `.sources`와 `ko` 모두 `_CLAUDE.md`처럼 앞에 `_`를 붙여 저장 |
| `.sources/batches/` | 단계별 번역 묶음 목록 (`원문 경로<TAB>번역 경로`) |
| `scripts/translation_plan.py` | 단계 분류, 진행 상황 계산, 묶음 만들기 |
| `scripts/build_ko.py` | 번역본을 모아 `ko.html` 생성 |
| `scripts/update_index.py` | `index.html`에 진행표·번역 링크 반영 |

## 단계

| 단계 | 대상 |
| --- | --- |
| 0 | `SKILL.md` 104개 |
| 1 | README, AGENTS/CLAUDE/GEMINI 지침, `docs/` 사용 가이드 |
| 2 | 슬래시 명령, 에이전트 정의, 훅 설명, pstack benny 자동화 |
| 3 | 스킬 보조 문서 (references, 프롬프트, playbook) |
| 4 | pstack statechart 스킬 자료 |
| 5 | Superpowers 설계 명세·구현 계획 |
| 6 | evals, tests, 이슈 템플릿 |
| 7 | Superpowers RELEASE-NOTES |

## 한 단계를 번역하는 순서

1. `python3 scripts/translation_plan.py --batches <단계>`로 아직 번역하지 않은 파일을 묶음(최대 8개)으로 나눈다.
2. 묶음마다 보조 에이전트 하나에 아래 "번역 지침"과 묶음 파일 경로를 주고 동시에 실행한다.
3. 끝나면 원문과 번역본의 제목·코드 블록·표·목록·문단 수를 비교해 빠진 부분이 없는지 확인한다.
4. 용어를 통일한다. "Common Rationalizations" 표는 `## 흔한 착각 → 바로잡기`, 열은 `| 흔한 착각 | 바로잡기 |`로 쓴다.
5. `python3 scripts/build_ko.py`와 `python3 scripts/update_index.py`를 실행한다.

## 번역 지침

- 모든 본문을 빠짐없이 자연스러운 한국어로 옮긴다. 설명은 합니다체로 쓰고, 지시형 체크리스트는 한 파일 안에서 문체를 통일한다. 내용을 더하거나 빼지 않는다.
- Markdown 구조(제목 단계, 목록, 표, 인용, 코드 블록, 순서)를 그대로 둔다.
- YAML 머리말은 키와 `name` 값을 그대로 두고 `description` 같은 사람이 읽는 값만 번역한다. 따옴표와 이스케이프를 유지해 YAML이 깨지지 않게 한다.
- 코드, 명령, 식별자, 출력은 그대로 두고 코드 안의 자연어 주석만 번역한다. 코드 블록 안이라도 에이전트에게 주는 영어 지시문(프롬프트 템플릿)은 번역한다.
- 인라인 코드, 파일 경로, URL, 링크 대상, 스킬 이름, CLI 옵션, API·제품 이름은 그대로 둔다. 링크 글자는 일반 문장이면 번역한다.
- HTML 태그와 주석, 표의 탭 구분 등 형식 문자는 그대로 둔다.
- 용어: skill=스킬, agent=에이전트, subagent=보조 에이전트, prompt=프롬프트, spec=명세, plan=계획, review=검토, test=테스트, commit=커밋, branch=브랜치, pull request=PR, hook=훅, context window=컨텍스트 창, red flag=위험 신호, verification=검증, rationalization=착각, your human partner=사람 파트너. 중요한 용어는 처음 나올 때 원어를 괄호로 붙일 수 있다. 예: 회귀(regression)
