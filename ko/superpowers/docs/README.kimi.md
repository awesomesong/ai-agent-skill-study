# Kimi Code용 Superpowers

[Kimi Code](https://github.com/MoonshotAI/kimi-code)에서 Superpowers를 사용하는 전체 가이드입니다.

## 설치

Superpowers는 Kimi Code의 플러그인 마켓플레이스에서 받을 수 있습니다.

플러그인 관리자를 엽니다.

```text
/plugins
```

`Marketplace` > `Superpowers`로 이동해 설치합니다.

이 저장소에서 직접 설치할 수도 있습니다.

```text
/plugins install https://github.com/obra/superpowers
```

아직 릴리스되지 않은 `dev` 브랜치를 검증하려면 브랜치를 명시해서 고정하세요.

```text
/plugins install https://github.com/obra/superpowers/tree/dev
```

Kimi Code는 플러그인 변경을 새 세션에 적용합니다. 플러그인을 설치, 업데이트, 활성화, 비활성화, 다시 불러온 뒤에는 `/new`로 새 세션을 시작하세요.

## 동작 방식

Kimi 플러그인 매니페스트는 `.kimi-plugin/plugin.json`에 있습니다.

이 매니페스트는 세 가지 일을 합니다.

1. Kimi Code가 기존 `skills/` 디렉터리를 가리키게 합니다.
2. 세션을 시작할 때 `sessionStart.skill`로 `using-superpowers`를 불러옵니다.
3. `skillInstructions`로 Kimi 전용 도구 매핑을 제공합니다.

Kimi Code는 이 저장소에서 Superpowers 스킬을 직접 읽습니다. 복사된 스킬, 심볼릭 링크, 훅, 추가 런타임 의존성은 없습니다.

## 도구 매핑

스킬은 특정 런타임의 도구 이름을 고정해서 쓰지 않고 동작을 설명합니다. Kimi Code에서는 다음과 같이 연결됩니다.

- "사용자에게 묻기" / "확인 질문하기" -> `AskUserQuestion`
- "할 일 만들기" / "할 일 목록에서 완료 표시" -> `TodoList`
- "보조 에이전트 호출" -> `Agent`
- "스킬 호출" -> Kimi Code의 기본 `Skill` 도구
- "파일 읽기" / "파일 쓰기" / "파일 수정" -> `Read`, `Write`, `Edit`
- "셸 명령 실행" -> `Bash`
- "파일 내용 검색" -> `Grep`
- "경로나 패턴으로 파일 찾기" -> `Glob`
- "URL 가져오기" -> `FetchURL`
- "웹 검색" -> `WebSearch`

## 업데이트

Kimi Code의 플러그인 관리자를 사용합니다.

```text
/plugins
```

Superpowers를 선택해 그곳에서 업데이트하세요. 업데이트한 뒤에는 `/new`로 새 세션을 시작합니다.

## 문제 해결

### 플러그인이 로드되지 않을 때

1. `/plugins info superpowers`를 실행해 진단 결과를 확인합니다.
2. 플러그인이 활성화되어 있는지 확인합니다.
3. 설치나 업데이트 뒤에 `/new`로 새 세션을 시작합니다.

### 저장소 URL로 직접 설치했는데 예전 릴리스가 설치될 때

Kimi Code는 저장소 URL만 주면 최신 GitHub 릴리스가 있을 경우 그것을 설치합니다. 다음 Superpowers 릴리스 전에 아직 릴리스되지 않은 변경을 테스트하려면 브랜치를 명시해서 설치하세요.

```text
/plugins install https://github.com/obra/superpowers/tree/dev
```

### 스킬이 작동하지 않을 때

1. `/plugins info superpowers`에서 플러그인이 활성화로 표시되는지 확인합니다.
2. `/new`로 새 세션을 시작합니다.
3. 합격 확인용 프롬프트 `Let's make a react todo list`를 시도해 보세요. 제대로 설치되었다면 코드를 쓰기 전에 `brainstorming`이 로드되어야 합니다.
