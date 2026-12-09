# 접근성 체크리스트

WCAG 2.2 AA 준수를 위한 빠른 참조입니다. 인터페이스를 만들 때는 `frontend-ui-engineering`을, 감사하고 개선할 때는 `accessibility-engineering`을 사용합니다.

## 목차

- [필수 점검](#필수-점검)
- [자주 쓰는 HTML 패턴](#자주-쓰는-html-패턴)
- [테스트 도구](#테스트-도구)
- [빠른 참조: ARIA 라이브 리전](#빠른-참조-aria-라이브-리전)
- [흔한 안티패턴](#흔한-안티패턴)

## 필수 점검

### 키보드 탐색
- [ ] 모든 상호작용 요소를 Tab 키로 포커스할 수 있다
- [ ] 포커스 순서가 시각적·논리적 순서를 따른다
- [ ] 포커스가 눈에 보인다(포커스된 요소에 윤곽선/링)
- [ ] 커스텀 위젯이 키보드를 지원한다(Enter로 활성화, Escape로 닫기)
- [ ] 키보드 트랩이 없다(사용자가 언제든 Tab으로 컴포넌트에서 벗어날 수 있다)
- [ ] 페이지 맨 위에 본문으로 건너뛰기 링크가 있고, 적어도 키보드 포커스 때 보인다
- [ ] 모달은 열려 있는 동안 포커스를 가두고, 닫을 때 포커스를 되돌린다

### 스크린 리더
- [ ] 모든 이미지에 `alt` 텍스트가 있다(장식용 이미지는 `alt=""`)
- [ ] 모든 폼 입력에 연결된 레이블이 있다(`<label>` 또는 `aria-label`)
- [ ] 버튼과 링크에 설명적인 텍스트가 있다("여기를 클릭" 같은 것은 안 된다)
- [ ] 아이콘만 있는 버튼에 `aria-label`이 있다
- [ ] 페이지에 `<h1>`이 하나 있고 제목 단계를 건너뛰지 않는다
- [ ] 동적 콘텐츠 변경이 안내된다(`aria-live` 리전)
- [ ] 표에 scope가 있는 `<th>` 헤더가 있다

### 시각
- [ ] 텍스트 대비가 일반 텍스트는 4.5:1 이상, 큰 텍스트(최소 18pt / 24 CSS px, 굵은 글씨는 14pt / 약 18.67 CSS px)는 3:1 이상이다. 기준에 못 미치는 대비 비율을 기준값으로 반올림하지 않는다.
- [ ] UI 컴포넌트의 배경 대비가 3:1 이상이다
- [ ] 색만으로 정보를 전달하지 않는다
- [ ] 레이아웃이 깨지지 않고 텍스트를 200%까지 키울 수 있다
- [ ] 초당 3회를 넘게 깜박이는 콘텐츠가 없다

### 폼
- [ ] 모든 입력에 눈에 보이는 레이블이 있다
- [ ] 필수 필드를 표시한다(색만으로 표시하지 않는다)
- [ ] 오류 메시지가 구체적이고 해당 필드와 연결된다
- [ ] 오류 상태를 색 외에도(아이콘, 텍스트, 테두리) 보여 준다
- [ ] 폼 제출 오류를 요약하고 포커스할 수 있게 한다
- [ ] 알려진 필드에 autocomplete를 쓴다(예: `type="email" autocomplete="email"`)

### 콘텐츠
- [ ] 언어를 선언한다(`<html lang="en">`)
- [ ] 페이지에 설명적인 `<title>`이 있다
- [ ] 링크가 주변 텍스트와 구별된다(색만으로 구별하지 않는다)
- [ ] 터치 대상이 24x24 CSS px을 충족한다(SC 2.5.8, AA. 간격과 예외 규칙 포함). 44x44 CSS px은 강화된 AAA 목표다(SC 2.5.5)
- [ ] 의미 있는 빈 상태를 제공한다(빈 화면이 아니다)

## 자주 쓰는 HTML 패턴

### 버튼 vs. 링크

```html
<!-- 동작에는 <button>을 사용 -->
<button onClick={handleDelete}>Delete Task</button>

<!-- 이동에는 <a>를 사용 -->
<a href="/tasks/123">View Task</a>

<!-- div/span을 버튼으로 쓰지 말 것 -->
<div onClick={handleDelete}>Delete</div>  <!-- BAD -->
```

### 폼 레이블

```html
<!-- 명시적 레이블 연결 -->
<label for="email">Email address</label>
<input id="email" type="email" required />

<!-- 암시적 감싸기 -->
<label>
  Email address
  <input type="email" required />
</label>

<!-- 숨은 레이블 (눈에 보이는 레이블이 더 좋음) -->
<input type="search" aria-label="Search tasks" />
```

### ARIA 역할

```html
<!-- 내비게이션 -->
<nav aria-label="Main navigation">...</nav>
<nav aria-label="Footer links">...</nav>

<!-- 상태 메시지 -->
<div role="status" aria-live="polite">Task saved</div>

<!-- 경고 메시지 -->
<div role="alert">Error: Title is required</div>

<!-- 모달 대화상자 -->
<dialog aria-modal="true" aria-labelledby="dialog-title">
  <h2 id="dialog-title">Confirm Delete</h2>
  ...
</dialog>

<!-- 로딩 상태 -->
<div role="status" aria-busy="true" aria-label="Loading tasks">
  <Spinner />
</div>
```

### 접근 가능한 목록

```html
<ul role="list" aria-label="Tasks">
  <li>
    <input type="checkbox" id="task-1" aria-label="Complete: Buy groceries" />
    <label for="task-1">Buy groceries</label>
  </li>
</ul>
```

## 테스트 도구

```bash
# 자동 감사 (브라우저 드라이버 동작을 반복 가능하게 하려고 버전을 고정)
npx --yes @axe-core/cli@4.13.0 http://localhost:3000 --exit
npx --yes pa11y@9.1.1 http://localhost:3000

# 브라우저에서
# Chrome DevTools → Lighthouse → Accessibility
# Chrome DevTools → Elements → Accessibility tree

# 스크린 리더 테스트
# macOS: VoiceOver (Cmd + F5)
# Windows: NVDA (무료) 또는 JAWS
# Linux: Orca
```

## 빠른 참조: ARIA 라이브 리전

| 값 | 동작 | 용도 |
|-------|----------|---------|
| `aria-live="polite"` | 다음 멈춤 때 안내 | 상태 갱신, 저장 확인 |
| `aria-live="assertive"` | 즉시 안내 | 오류, 시간에 민감한 경고 |
| `role="status"` | `polite`와 같음 | 상태 메시지 |
| `role="alert"` | `assertive`와 같음 | 오류 메시지 |

## 흔한 안티패턴

| 안티패턴 | 문제 | 해결 |
|---|---|---|
| 버튼으로 쓴 `div` | 포커스할 수 없고 키보드 지원이 없음 | `<button>` 사용 |
| `alt` 텍스트 누락 | 스크린 리더에서 이미지가 보이지 않음 | 설명적인 `alt` 추가 |
| 색만으로 구분한 상태 | 색맹 사용자에게 보이지 않음 | 아이콘, 텍스트, 패턴 추가 |
| 자동 재생 미디어 | 혼란스럽고 멈출 수 없음 | 컨트롤을 추가하고 자동 재생하지 않음 |
| ARIA 없는 커스텀 드롭다운 | 키보드/스크린 리더로 사용할 수 없음 | 네이티브 `<select>` 또는 올바른 ARIA listbox 사용 |
| 포커스 윤곽선 제거 | 사용자가 현재 위치를 알 수 없음 | 윤곽선을 스타일링하고 제거하지 않음 |
| 빈 링크/버튼 | 설명 없이 "링크"만 안내됨 | 텍스트나 `aria-label` 추가 |
| `tabindex > 0` | 자연스러운 탭 순서가 깨짐 | `tabindex="0"` 또는 `-1`만 사용 |
