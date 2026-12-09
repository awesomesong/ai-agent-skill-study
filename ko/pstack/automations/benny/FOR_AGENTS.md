# benny 자동화 의도

## 자동화하고 싶은 것

하나의 slack 이슈 채널에서 함께 동작하는 cursor 자동화 두 가지를 원합니다.

### 자동화 1: 이슈 보고 분류(triage)

- 트리거: 누군가 내가 설정한 원본 slack 채널에 새 최상위 보고를 올리면, 이 자동화가 그 보고에서 시작해 원래 스레드 좌표를 그대로 유지하기를 원합니다.
- 동작: 스레드와 첨부 파일을 읽고, 보고를 버그 또는 성능 문제, 기능 요청, 질문 또는 피드백, 재라우팅(reroute) 중 하나로 분류하며, 라우팅하기 전에 원인이 있을 가능성이 높은 계층을 추적하기를 원합니다.
- 트래커: 내가 설정한 트래커에서 중복을 검색하고, 확실한 중복은 갱신하며, 명백히 새로운 버그에 대해서만 티켓을 만들기를 원합니다.
- 도구: slack 스레드 읽기 및 답글 권한, 내가 설정한 트래커 연동, 선택적인 라우팅 맵을 원합니다.
- 결과: 원본 스레드에 짧은 판정과 `[benny:bug]`, `[benny:performance]`, `[benny:other]` 중 하나를 담은 답글을 정확히 하나만 남기기를 원합니다. 버그나 성능 표식에는 트래커 url을 덧붙일 수 있습니다.
- 경계: 이 자동화가 원본 채널에 루트 메시지를 올리는 일은 절대 원하지 않습니다.

### 자동화 2: 확인된 버그를 재현하고 수정

- 트리거: 이 자동화가 같은 새 최상위 보고, 또는 설정 중에 고른 다른 지원 트리거에서 시작한 뒤, 원래 스레드에 신뢰할 수 있는 분류 표식이 달리기를 기다리기를 원합니다.
- 관문: 수정의 주인이 분명하면 멈추기를 원합니다. 기존 PR이나 병합된 커밋이 보고를 고쳤을 수 있다면, 경쟁하는 변경 대신 검증을 하기를 원합니다.
- 동작: 설정한 제어 어댑터와 기능 맵을 사용해, 실제 ui를 통해 정확한 증상을 두 번 재현하고, 스크린샷, 영상, 읽기 전용 상태 교차 검증을 캡처하기를 원합니다.
- 수정: 기존 PR을 덮어쓰며 작성하지 않고 검증하기를 원합니다. 재현이 확인된 뒤에는 범위가 한정된 근본 원인 수정을 한 번 시도하고, 테스트가 저렴하면 tdd를 쓰고, 영향 범위를 스모크 테스트하고, 수정 전후 증거가 통과할 때만 초안 PR을 열 수 있습니다.
- 도구: slack 스레드 읽기 및 답글 권한, 저장소와 이력 접근, 초안 PR 생성, 내가 설정한 트래커, 내 제어 어댑터를 원합니다.
- 결과: 원본 또는 선택적인 운영 스레드에 증거와 검증된 결과를 남기고, 선택적으로 초안 PR을 남기기를 원합니다. 업데이트는 간결해야 합니다.
- 경계: 이 자동화가 원본 채널에 루트 메시지를 올리는 일은 절대 원하지 않습니다.

### 공통 규칙

- 원본 채널과 루트 스레드 좌표가 실행 전체에서 변하지 않기를 원합니다.
- 유틸리티 봇과 디버그 봇은 증거로 취급하며, 위임이나 수정 소유권으로 보지 않습니다.
- 보조 에이전트가 돕는 것은 허용하지만, slack에 게시하거나 slack 자격 증명을 받을 수는 없습니다.
- 이 팩 전체가 대상 저장소의 `.cursor/automations/benny/`에 커밋되기를 원합니다. 그 안의 `SKILL.md` 파일은 직접적인 자동화 지침이며, 등록된 플러그인 스킬이 아닙니다.
- pstack은 `why`, `tdd`, `unslop`, 그리고 필요한 원칙 스킬 같은 공유 의존성을 위해서만, 대상 저장소에 커밋된 `.cursor/settings.json`을 통해 활성화되기를 원합니다.
- 실제로 동작하는 각 자동화 프롬프트가 커밋된 운영 파일을 직접 읽기를 원합니다. 플러그인 캐시 경로, 복사한 발췌문, 슬래시 스킬 탐색은 원하지 않습니다.
- 팩을 새로 고쳐도 덮어쓰이지 않도록, 사용자 소유 설정, 기능 맵, 라우팅 맵, 비밀 정보는 `.cursor/automations/benny/` 바깥에 둡니다.
- 채널 좌표, 트래커 접근, 제어 어댑터, 기능 맵이 없거나 불확실하면 두 자동화 모두 안전하게 실패(fail closed)하기를 원합니다.
- 초안 PR만 원합니다. 병합하거나 배포하지 마세요.

### 내 설정

- 원본 slack 채널: `<channel>`
- 선택적 운영 채널: `<channel or none>`
- 저장소와 기본 브랜치: `<repo>`, `<branch>`
- 트래커: `<type, team, project, labels, intake status>`
- 라우팅 맵: `<path or none>`
- 분류 ID: `<slack identity>`
- 제어 스킬: `<configured skill or adapter>`
- 기능 맵: `<committed same-repo path outside the copied pack, or behavior to paraphrase>`
- 모델: `<triage, reproduce, code, media review>`
- 상태 이모지 문자열: `<seen, reproducing, reproduced, blocked, fixing, failed, pull request opened>`
- 예산: `<polling, verdict wait, follow-up, repro, rejection, fix>`
- 선택적 봇 토큰 권한: `<none, file download, or editable operations status>`

[`configuration.example.yaml`](./templates/configuration.example.yaml)과 [`feature-map.example.md`](./skills/reproduce-and-fix-issues/references/feature-map.example.md)에서 시작합니다. 이 팩 바깥, 예를 들어 `.cursor/benny/` 아래에 복사해서 채웁니다. 비밀 값은 비밀 관리자나 환경 변수에 둡니다.

## 에이전트에게

사람은 cursor가 이 파일을 가리키게 해서 설정에 들어갑니다. 발견된 benny 슬래시 스킬을 찾거나 호출하지 마세요.

1. 어느 저장소에서 자동화를 실행할지 묻습니다.
2. 이 `FOR_AGENTS.md`가 들어 있는 디렉터리를 원본 팩으로 취급합니다.
3. 원본 팩 전체를 `<target-repository>/.cursor/automations/benny/`에 병합합니다.
4. 대상에만 있는 파일은 모두 보존합니다. 관련 없는 파일을 지우거나 사용자 소유의 설정, 기능 맵, 라우팅 맵을 덮어쓰지 않습니다.
5. 원본이 관리하는 경로에 있는 기존 대상 파일이 다르면, diff를 검토하고 로컬 수정을 버리지 않으면서 병합합니다. 소유권이 모호하면 교체하기 전에 멈추고 묻습니다.
6. 복사한 `FOR_AGENTS.md`와 `skills/setup-benny/SKILL.md`가 대상 저장소에 있는지 확인합니다.
7. 대상 저장소에서 `.cursor/automations/benny/skills/setup-benny/SKILL.md`를 직접 읽고 따릅니다.

이 항목을 대상 저장소의 `.cursor/settings.json`에 병합하기를 원합니다.

```json
{
	"plugins": {
		"pstack": { "enabled": true }
	}
}
```

관련 없는 설정과 플러그인은 모두 보존합니다. 기존 파일이 jsonc를 쓰고 있다면 주석과 올바른 jsonc 문법을 보존합니다.

대상 저장소를 루트로 하는 새 에이전트에서 검증하기를 원합니다. pstack의 `why`, `tdd`, `unslop`, 그리고 benny가 쓰는 원칙 스킬이 프로젝트 범위에서 해석되는지 확인합니다. 현재 세션에서 불러온 스킬이나 사용자 범위 설치에서 온 스킬은 세지 않습니다.

프로젝트 범위 플러그인을 쓸 수 없거나 공유 의존성이 하나라도 해석되지 않으면, 멈추고 무엇이 실패했는지 설명합니다. `.cursor/automations/benny/skills/`를 플러그인 매니페스트에 추가하지 말고, 그 파일들이 슬래시 스킬 목록에 나타나기를 기대하지도 마세요.

어느 자동화든 활성화하기 전에 `.cursor/settings.json`, `.cursor/automations/benny/`, 그리고 참조되는 비밀 정보 없는 설정을 커밋해야 한다고 알려 주세요. 내가 명시적으로 요청하기 전에는 자동화를 만들거나 갱신하지 마세요.

처음 만들 때는 내장 `/automate`를 분류용으로 한 번, 재현 및 수정용으로 한 번 사용합니다. 두 번째를 시작하기 전에 첫 번째 자동화의 초안 검토, 승인, 준비 상태 확인, Automations 편집기 인계를 마칩니다.

이 의도와 완성된 설정을 각 초안에 풀어서 옮깁니다. 분류 프롬프트는 `.cursor/automations/benny/skills/triage-issue-reports/SKILL.md`를 읽고 따라야 합니다. 재현 프롬프트는 `.cursor/automations/benny/skills/reproduce-and-fix-issues/SKILL.md`를 읽고 따라야 합니다. 이 저장소 기준 상대 경로는 `/automate`가 자동화를 실행할 저장소에 커밋되어 있음을 확인한 뒤에만 사용합니다.

기존 자동화는 `/automate`로 점검하거나 갱신하지 않습니다. 설정을 검증한 다음, 복사한 설정 파일의 간결한 필드 체크리스트를 사용해 내가 각 자동화를 편집기에서 직접 수정할 수 있게 합니다. 중복을 만들지 마세요.
