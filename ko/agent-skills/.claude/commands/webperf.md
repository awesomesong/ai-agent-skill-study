---
description: web-performance-auditor 페르소나로 웹 성능 감사를 실행합니다
disable-model-invocation: true
---

`/webperf`는 웹 애플리케이션만을 대상으로 합니다. 유틸리티 라이브러리, CLI, 브라우저에 보이는 출력이 없는 서버 전용 코드에는 쓰지 않습니다.

## 모드 정하기

**심층(Deep) 모드** — 아래 중 하나라도 사용할 수 있으면 활성화합니다.
- Lighthouse JSON 보고서 파일 (예: `npx lighthouse <url> --output json --output-path ./report.json`, 또는 Chrome DevTools MCP CLI의 `npx -p chrome-devtools-mcp chrome-devtools navigate_page 1 --url <url> && npx -p chrome-devtools-mcp chrome-devtools lighthouse_audit 1 --output-format=json`)
- PageSpeed Insights JSON 응답 (Lighthouse와 CrUX 포함)
- CrUX API 응답 (`CRUX_API_KEY` 또는 `GOOGLE_API_KEY` 필요)
- DevTools 성능 트레이스
- 실제 URL과 하네스에 설정된 `chrome-devtools` MCP 서버 (에이전트가 `lighthouse_audit`과 `performance_*` 도구로 직접 지표를 수집할 수 있습니다)
- 로컬에서 호출한 Chrome DevTools MCP CLI (`npx -p chrome-devtools-mcp chrome-devtools <tool>` 또는 `npm i -g chrome-devtools-mcp` 이후) — 사용자가 `chrome-devtools navigate_page 1 --url <url> && chrome-devtools lighthouse_audit 1 --output-format=json` 같은 명령을 실행하고 JSON 출력을 에이전트에게 전달합니다

**빠른(Quick) 모드** — 위 항목이 하나도 없을 때의 기본값입니다. 에이전트가 소스 코드에서 구조적 안티패턴을 훑어보고, 모든 발견 사항에 `potential impact`(잠재적 영향) 표시를 붙입니다.

## 감사 실행

`web-performance-auditor` 보조 에이전트를 띄웁니다. 다음을 명시적으로 전달합니다.

- 검토 대상 파일, 컴포넌트 또는 diff
- 아티팩트 경로(Lighthouse JSON, PSI JSON, CrUX 응답, 트레이스) 또는 붙여 넣은 JSON 내용
- 알고 있다면 대상 URL 또는 페이지 이름
- 예상하는 모드(Quick 또는 Deep)에 대한 메모. 심층 모드를 의도했는데 입력이 빠졌다면 에이전트가 이를 알려 줍니다

보조 에이전트는 점수표(출처가 있는 값만 채웁니다), 순위를 매긴 발견 사항 목록, 긍정적인 관찰, 선제적 권고를 돌려줍니다.

## 출력

전체 감사 보고서를 사용자에게 그대로 돌려줍니다. 단일 페르소나 명령이므로 종합이나 병합 단계는 필요 없습니다.
