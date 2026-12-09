# 근본 원인 추적

## 개요

버그는 호출 스택 깊은 곳에서 드러나는 경우가 많습니다(엉뚱한 디렉터리에서 git init이 실행됨, 파일이 엉뚱한 위치에 생성됨, 데이터베이스가 잘못된 경로로 열림). 오류가 나타난 곳에서 고치고 싶은 것이 본능이지만, 그것은 증상을 치료하는 것입니다.

**핵심 원칙:** 원래의 방아쇠를 찾을 때까지 호출 체인을 거슬러 추적한 다음, 근원에서 고치세요.

## 사용하는 때

```dot
digraph when_to_use {
    "버그가 스택 깊은 곳에서 나타나는가?" [shape=diamond];
    "거슬러 추적할 수 있는가?" [shape=diamond];
    "증상 지점에서 수정" [shape=box];
    "원래의 방아쇠까지 추적" [shape=box];
    "더 좋음: 다층 방어도 추가" [shape=box];

    "버그가 스택 깊은 곳에서 나타나는가?" -> "거슬러 추적할 수 있는가?" [label="yes"];
    "거슬러 추적할 수 있는가?" -> "원래의 방아쇠까지 추적" [label="yes"];
    "거슬러 추적할 수 있는가?" -> "증상 지점에서 수정" [label="no - 막다른 길"];
    "원래의 방아쇠까지 추적" -> "더 좋음: 다층 방어도 추가";
}
```

**다음 경우에 사용하세요.**
- 오류가 실행 깊은 곳에서 발생한다 (진입점이 아니다)
- 스택 트레이스에 긴 호출 체인이 보인다
- 잘못된 데이터가 어디서 비롯되었는지 불분명하다
- 어떤 테스트/코드가 문제를 일으키는지 찾아야 한다

## 추적 과정

### 1. 증상을 관찰한다
```
Error: git init failed in ~/project/packages/core
```

### 2. 직접적인 원인을 찾는다
**어떤 코드가 이것을 직접 일으키는가?**
```typescript
await execFileAsync('git', ['init'], { cwd: projectDir });
```

### 3. 묻는다: 이것을 누가 호출했는가?
```typescript
WorktreeManager.createSessionWorktree(projectDir, sessionId)
  → called by Session.initializeWorkspace()
  → called by Session.create()
  → called by test at Project.create()
```

### 4. 계속 위로 추적한다
**어떤 값이 전달되었는가?**
- `projectDir = ''` (빈 문자열!)
- 빈 문자열을 `cwd`로 쓰면 `process.cwd()`로 해석된다
- 그것은 소스 코드 디렉터리다!

### 5. 원래의 방아쇠를 찾는다
**빈 문자열은 어디서 왔는가?**
```typescript
const context = setupCoreTest(); // Returns { tempDir: '' }
Project.create('name', context.tempDir); // Accessed before beforeEach!
```

## 스택 트레이스 추가하기

직접 추적할 수 없을 때는 계측 코드를 추가하세요.

```typescript
// 문제가 되는 동작 직전에
async function gitInit(directory: string) {
  const stack = new Error().stack;
  console.error('DEBUG git init:', {
    directory,
    cwd: process.cwd(),
    nodeEnv: process.env.NODE_ENV,
    stack,
  });

  await execFileAsync('git', ['init'], { cwd: directory });
}
```

**중요:** 테스트에서는 `console.error()`를 쓰세요 (logger는 출력되지 않을 수 있습니다)

**실행하고 캡처하기:**
```bash
npm test 2>&1 | grep 'DEBUG git init'
```

**스택 트레이스 분석하기:**
- 테스트 파일 이름을 찾는다
- 호출을 일으키는 줄 번호를 찾는다
- 패턴을 식별한다 (같은 테스트인가? 같은 매개변수인가?)

## 어떤 테스트가 오염을 일으키는지 찾기

테스트 중에 무언가가 나타나는데 어떤 테스트 때문인지 모를 때:

이 디렉터리의 이분 탐색 스크립트 `find-polluter.sh`를 사용하세요.

```bash
bash ./find-polluter.sh '.git' 'src/**/*.test.ts'
```

테스트를 하나씩 실행하다가 첫 번째 오염자에서 멈춥니다. 사용법은 스크립트를 보세요.

## 실제 사례: 비어 있는 projectDir

**증상:** `packages/core/`(소스 코드)에 `.git`이 생성됨

**추적 체인:**
1. `git init`이 `process.cwd()`에서 실행됨 ← 비어 있는 cwd 매개변수
2. WorktreeManager가 비어 있는 projectDir로 호출됨
3. Session.create()가 빈 문자열을 전달함
4. 테스트가 beforeEach보다 먼저 `context.tempDir`에 접근함
5. setupCoreTest()가 처음에는 `{ tempDir: '' }`를 반환함

**근본 원인:** 최상위 변수 초기화가 빈 값에 접근함

**수정:** tempDir를 getter로 만들어 beforeEach 전에 접근하면 예외를 던지게 함

**다층 방어도 추가:**
- 1층: Project.create()가 디렉터리를 검증함
- 2층: WorkspaceManager가 비어 있지 않은지 검증함
- 3층: NODE_ENV 가드가 tmpdir 밖에서의 git init을 거부함
- 4층: git init 전에 스택 트레이스 로깅

## 핵심 원칙

```dot
digraph principle {
    "직접적인 원인을 찾음" [shape=ellipse];
    "한 단계 위로 추적할 수 있는가?" [shape=diamond];
    "거슬러 추적" [shape=box];
    "이것이 근원인가?" [shape=diamond];
    "근원에서 수정" [shape=box];
    "각 계층에 검증 추가" [shape=box];
    "버그가 불가능해짐" [shape=doublecircle];
    "증상만 고치는 일은 절대 금지" [shape=octagon, style=filled, fillcolor=red, fontcolor=white];

    "직접적인 원인을 찾음" -> "한 단계 위로 추적할 수 있는가?";
    "한 단계 위로 추적할 수 있는가?" -> "거슬러 추적" [label="yes"];
    "한 단계 위로 추적할 수 있는가?" -> "증상만 고치는 일은 절대 금지" [label="no"];
    "거슬러 추적" -> "이것이 근원인가?";
    "이것이 근원인가?" -> "거슬러 추적" [label="no - 계속 간다"];
    "이것이 근원인가?" -> "근원에서 수정" [label="yes"];
    "근원에서 수정" -> "각 계층에 검증 추가";
    "각 계층에 검증 추가" -> "버그가 불가능해짐";
}
```

**오류가 나타난 곳에서만 고치는 일은 절대 하지 마세요.** 거슬러 올라가 원래의 방아쇠를 찾으세요.

## 스택 트레이스 팁

**테스트에서:** logger가 아니라 `console.error()`를 쓰세요. logger는 출력이 억제될 수 있습니다
**동작 전에:** 위험한 동작이 실패한 뒤가 아니라 그 전에 로그를 남기세요
**맥락을 포함하세요:** 디렉터리, cwd, 환경 변수, 타임스탬프
**스택을 캡처하세요:** `new Error().stack`은 전체 호출 체인을 보여 줍니다

## 실제 효과

디버깅 세션(2025-10-03)에서:
- 5단계 추적으로 근본 원인을 찾음
- 근원에서 수정함 (getter 검증)
- 4겹의 방어를 추가함
- 테스트 1847개 통과, 오염 없음
