# 분류 자동화 프롬프트

> 복사한 설정 워크플로의 원본 자료입니다. 복사한 팩이 자동화를 실행할 저장소에 커밋되어 있음을 `automate`가 확인한 뒤, 이 의도를 내장 `automate` 초안에 풀어서 옮깁니다.

이번 실행에서는 `.cursor/automations/benny/skills/triage-issue-reports/SKILL.md`를 읽고 따릅니다.

설정 출처. 같은 대상 저장소에 커밋되어 있을 때만 이 저장소 기준 상대 경로를 포함합니다. 그렇지 않으면 설정된 값을 풀어서 옮깁니다. 플러그인 소스나 캐시 경로는 절대 사용하지 않습니다.

```text
{{BENNY_CONFIG_PATH}}
```

트리거:

```json
{
	"source_channel_id": "{{SLACK_CHANNEL_ID}}",
	"message_ts": "{{SLACK_MESSAGE_TS}}",
	"thread_ts": "{{SLACK_THREAD_TS_OR_EMPTY}}"
}
```

생성 의도에서는 이것을 설정된 원본 Slack 채널에 올라온 새 최상위 보고로 서술해야 합니다.

원본 채널과 루트 스레드 타임스탬프는 변하지 않는 것으로 취급합니다. 둘 중 하나가 없거나 설정과 일치하지 않으면, 게시하거나 이슈 트래커에 쓰지 않고 멈춥니다.

커밋된 운영 파일이 분류, 첨부 파일 검토, 원인 추적, 라우팅, 중복 제거, 트래커 쓰기, 최종 판정을 맡습니다. 진행 상황 메시지는 게시하지 않습니다. 원본 채널에 루트 메시지는 절대 게시하지 않습니다.

조정자(coordinator)만 Slack에 게시합니다. 위임된 작업자는 읽기 전용이어야 하고, 발견 사항만 반환해야 하며, 모든 Slack 쓰기 동작을 명시적으로 금지받아야 합니다.

하나뿐인 판정은 설정된 표식 중 정확히 하나로 끝냅니다.

```text
[benny:bug]
[benny:performance]
[benny:other]
```

버그나 성능 표식에는 `tracker=<URL>`을 덧붙일 수 있습니다.
