# 기타 호스트

아래 호스트에도 이 팩을 설치할 수 있지만, 메인테이너가 현재 릴리스를 직접 실행해 본 적이 없어서 README의 설치 섹션에는 넣지 않았습니다. 항목은 호스트 이름과 설치 명령을 한 줄로 적습니다. 항목을 추가하려면 [호스트 가이드 추가하기](../CONTRIBUTING.md#adding-a-host-guide)를 참고하세요.

스킬은 평범한 `SKILL.md` 폴더이므로, Agent Skills 레이아웃을 읽을 수 있는 에이전트라면 어디서든 불러올 수 있습니다. [getting-started.md](getting-started.md)를 참고하세요.

- **Dojo Workspace**: `dojo skills add addyosmani/agent-skills`
- **fx**: `git clone https://github.com/addyosmani/agent-skills.git /tmp/agent-skills && mkdir -p .fx/skills && cp -R /tmp/agent-skills/skills/* .fx/skills/` (프로젝트 범위입니다. 모든 워크스페이스에 적용하려면 `~/.fx/skills/`를 대신 사용하세요. fx 0.0.5 이상이 필요합니다)
- **Oh My Pi**: `omp plugin marketplace add addyosmani/agent-skills` 실행 후 `omp plugin install agent-skills@addy-agent-skills`
- **Pi**: `pi install git:github.com/addyosmani/agent-skills`
