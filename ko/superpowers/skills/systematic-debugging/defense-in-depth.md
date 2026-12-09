# 다층 방어 검증

## 개요

잘못된 데이터가 원인인 버그를 고칠 때, 한 곳에 검증을 추가하면 충분하다고 느끼기 쉽습니다. 하지만 그 검사 하나는 다른 코드 경로, 리팩터링, 목(mock)에 의해 우회될 수 있습니다.

**핵심 원칙:** 데이터가 지나가는 모든 계층에서 검증합니다. 버그를 구조적으로 불가능하게 만듭니다.

## 왜 여러 계층인가

검증 한 곳: "버그를 고쳤다"
검증 여러 계층: "버그를 불가능하게 만들었다"

계층마다 잡아내는 경우가 다릅니다.
- 진입점 검증이 대부분의 버그를 잡습니다
- 비즈니스 로직이 예외적인 경우를 잡습니다
- 환경 가드가 특정 맥락의 위험을 막습니다
- 디버그 로깅은 다른 계층이 실패했을 때 도움이 됩니다

## 네 가지 계층

### 계층 1: 진입점 검증
**목적:** API 경계에서 명백히 잘못된 입력을 거부합니다

```typescript
function createProject(name: string, workingDirectory: string) {
  if (!workingDirectory || workingDirectory.trim() === '') {
    throw new Error('workingDirectory cannot be empty');
  }
  if (!existsSync(workingDirectory)) {
    throw new Error(`workingDirectory does not exist: ${workingDirectory}`);
  }
  if (!statSync(workingDirectory).isDirectory()) {
    throw new Error(`workingDirectory is not a directory: ${workingDirectory}`);
  }
  // ... 계속 진행
}
```

### 계층 2: 비즈니스 로직 검증
**목적:** 이 작업에 맞는 데이터인지 확인합니다

```typescript
function initializeWorkspace(projectDir: string, sessionId: string) {
  if (!projectDir) {
    throw new Error('projectDir required for workspace initialization');
  }
  // ... 계속 진행
}
```

### 계층 3: 환경 가드
**목적:** 특정 맥락에서 위험한 작업을 막습니다

```typescript
async function gitInit(directory: string) {
  // 테스트에서는 임시 디렉터리 밖의 git init을 거부한다
  if (process.env.NODE_ENV === 'test') {
    const normalized = normalize(resolve(directory));
    const tmpDir = normalize(resolve(tmpdir()));

    if (!normalized.startsWith(tmpDir)) {
      throw new Error(
        `Refusing git init outside temp dir during tests: ${directory}`
      );
    }
  }
  // ... 계속 진행
}
```

### 계층 4: 디버그 계측
**목적:** 사후 분석을 위한 컨텍스트를 포착합니다

```typescript
async function gitInit(directory: string) {
  const stack = new Error().stack;
  logger.debug('About to git init', {
    directory,
    cwd: process.cwd(),
    stack,
  });
  // ... 계속 진행
}
```

## 패턴 적용하기

버그를 찾았을 때:

1. **데이터 흐름을 추적합니다** - 잘못된 값은 어디서 생겼는가? 어디서 쓰이는가?
2. **모든 체크포인트를 매핑합니다** - 데이터가 지나가는 모든 지점을 나열합니다
3. **계층마다 검증을 추가합니다** - 진입점, 비즈니스, 환경, 디버그
4. **각 계층을 테스트합니다** - 계층 1을 우회해 보고, 계층 2가 잡아내는지 확인합니다

## 세션 사례

버그: 빈 `projectDir` 때문에 소스 코드 안에서 `git init`이 실행됨

**데이터 흐름:**
1. 테스트 설정 → 빈 문자열
2. `Project.create(name, '')`
3. `WorkspaceManager.createWorkspace('')`
4. `git init`이 `process.cwd()`에서 실행됨

**추가한 네 계층:**
- 계층 1: `Project.create()`가 비어 있지 않은지/존재하는지/쓰기 가능한지 검증
- 계층 2: `WorkspaceManager`가 projectDir이 비어 있지 않은지 검증
- 계층 3: `WorktreeManager`가 테스트에서 tmpdir 밖의 git init을 거부
- 계층 4: git init 전에 스택 트레이스 로깅

**결과:** 1847개 테스트가 모두 통과했고, 버그를 재현할 수 없게 되었습니다

## 핵심 통찰

네 계층이 모두 필요했습니다. 테스트하는 동안 각 계층이 다른 계층이 놓친 버그를 잡아냈습니다.
- 서로 다른 코드 경로가 진입점 검증을 우회했습니다
- 목이 비즈니스 로직 검사를 우회했습니다
- 다른 플랫폼의 예외적인 경우에는 환경 가드가 필요했습니다
- 디버그 로깅이 구조적 오용을 찾아냈습니다

**검증 지점 하나에서 멈추지 마세요.** 모든 계층에 검사를 추가합니다.
