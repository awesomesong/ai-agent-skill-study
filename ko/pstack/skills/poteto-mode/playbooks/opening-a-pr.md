### PR 열기

다른 모든 플레이북의 끝에서 호출됩니다.

트렁크에서 딴 git 작업 트리에서 작업하고, 관련 없는 작업은 그 안에 넣지 마세요. 작고 병합 가능한 커밋으로 리베이스하세요. 커밋 전에 diff에 대해 `cursor-team-kit`의 `/deslop`을 실행하세요.

제목: `type(scope): subject`. 변경을 담은 실제 심볼이 있으면 그 이름을 쓰세요. 본문: 40줄 이내의 1분 브리핑으로, 다음 `##` 제목을 순서대로 쓰고 비어 있는 것은 뺍니다. `## Why`, `## What changed`, `## Scope`, `## Tradeoffs`(검토자가 아니었다면 물어봤을 기각된 대안만), `## Blast Radius`, `## Verification`.

후속 작업은 베이스 브랜치별로 쌓으세요. PR은 준비 완료 상태로 열되, 실행에서 제공하는 PR 도구에 `draft: false`를 줘서 엽니다. 그런 도구가 없으면 `--draft` 없이 `gh pr create`를 쓰거나, Origin의 CLI가 저장소를 해석할 수 있으면 `origin pr create --status open`을 쓰세요. PR을 열었다고 베이비싯이 시작되는 것은 아닙니다.
