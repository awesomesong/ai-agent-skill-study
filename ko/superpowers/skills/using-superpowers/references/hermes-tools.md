# Hermes Agent 도구 대응표

스킬은 동작("보조 에이전트를 투입한다", "할 일을 만든다", "파일을 읽는다")으로 말합니다. Hermes Agent에서는 이 동작이 아래 도구로 대응됩니다.

## 도구

| 스킬이 요청하는 동작 | Hermes 도구 |
|---|---|
| 파일 읽기 | `read_file` |
| 새 파일 만들기 | `write_file` |
| 파일 편집(부분 패치) | `patch` |
| 셸 명령 실행 | `terminal` |
| 파일 내용 검색 | `search_files` |
| 이름으로 파일 찾기 | `find`를 쓰는 `terminal` |
| URL 가져오기 / 웹페이지 읽기 | `web_extract(urls=[...])` |
| 웹 검색 | `web_search(query=...)` |
| 보조 에이전트 투입 | `delegate_task(goal=..., context=..., toolsets=[...], role="leaf")` |
| 작업 추적 | `todo` 도구 |
| 스킬 호출 | `skill_view("skill-name")` |

## 지시 파일

스킬이 "지시 파일"을 언급하면, Hermes Agent에서는 프로젝트 디렉터리의 **`AGENTS.md`**, 또는 전역으로 쓰는 **`SOUL.md`**(`~/.hermes/SOUL.md`)를 뜻합니다.

## 스킬 호출

Hermes Agent에는 `skill_view`와 `skills_list` 도구가 있는 `skills` 툴셋이 있습니다.
superpowers 스킬을 호출하려면 다음을 사용하세요.

```
skill_view("brainstorming")
skill_view("test-driven-development")
```

`skill_view`가 superpowers 스킬을 찾지 못하면(플러그인이 완전히 등록하기
전까지는 카탈로그에 나타나지 않을 수 있습니다) SKILL.md를 직접 읽는
방식으로 대체합니다.

```
read_file(path="~/.hermes/plugins/superpowers/skills/<skill-name>/SKILL.md")
```

이 대체 방식은 네이티브 스킬 로딩이 없는 다른 하네스가 쓰는 것과 같은 메커니즘입니다.

## 보조 에이전트 투입

병렬 또는 순차 작업 흐름을 위해 격리된 보조 에이전트를 띄울 때는 `delegate_task`를 사용하세요.

```
delegate_task(goal="...", context="...", toolsets=[...], role="leaf")
```

`delegate_task`를 쓸 수 없으면 도구 호출을 지어내지 말고 그 작업을 직접 인라인으로 처리하세요.

## 작업 추적

세션 안에서 작업을 추적할 때는 `todo` 도구를 사용하세요. 여러 에이전트가 쓰는 작업 보드에는 가능하면 `hermes kanban` CLI를 사용하세요. 이전의 `TodoWrite` 언급은 작업 추적 동작으로 취급하세요.
