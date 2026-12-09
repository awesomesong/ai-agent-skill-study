# benny

benny는 slack 이슈 보고용 cursor 자동화 두 가지를 제공합니다. 하나는 각 보고를 분류(triage)합니다. 다른 하나는 확인된 버그를 재현하고 작은 초안 수정을 준비할 수도 있습니다.

이 디렉터리의 파일은 잠들어 있는 설정 및 자동화 원본입니다. 슬래시 스킬로는 나타나지 않습니다.

## 설정하기

1. cursor가 [`FOR_AGENTS.md`](./FOR_AGENTS.md)를 가리키게 하고 대상 저장소를 지정합니다.
2. 설정 과정에서 이 디렉터리 전체를 대상의 `.cursor/automations/benny/`에 병합하게 합니다. 대상에만 있는 파일은 보존해야 하며, 로컬 수정을 덮어쓰지 말고 충돌을 검토해야 합니다.
3. 공유 의존성을 위해 설정 과정에서 대상 저장소의 `.cursor/settings.json`에 pstack을 활성화하게 합니다.

```json
{
	"plugins": {
		"pstack": { "enabled": true }
	}
}
```

4. 사용자 소유 설정은 복사한 팩 바깥, 예를 들어 `.cursor/benny/`에 둡니다. [`configuration.example.yaml`](./templates/configuration.example.yaml)과 [`feature-map.example.md`](./skills/reproduce-and-fix-issues/references/feature-map.example.md)를 적응시켜 사용합니다.
5. 어느 자동화든 활성화하기 전에 `.cursor/settings.json`, `.cursor/automations/benny/`, 그리고 비밀 정보가 없는 설정을 커밋합니다.
6. 새 자동화 초안을 각각 검토하거나 기존 자동화를 편집기에서 업데이트합니다. 그런 다음 무해한 테스트 보고를 보내 원본 채널의 모든 게시물이 원래 스레드에 머무르는지 확인합니다.
