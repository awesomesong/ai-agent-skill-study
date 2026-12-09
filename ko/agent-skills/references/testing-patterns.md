# 테스트 패턴 레퍼런스 (JavaScript/TypeScript)

Jest, React Testing Library, Supertest, Playwright를 쓰는 JavaScript/TypeScript 테스트 패턴을 빠르게 훑어볼 수 있는 레퍼런스입니다. `test-driven-development` 스킬의 보편 원칙을 보여 줍니다. 원칙(Arrange-Act-Assert, 이름 짓기, 목(mock) 규율, 안티패턴)은 어떤 생태계에서도 적용되며, 여기 나온 문법과 도구만 JS/TS에 한정됩니다. 다른 스택에서는 같은 원칙을 따르되 저장소의 테스트 프레임워크와 명령을 사용하세요.

## 목차

- [테스트 구조 (Arrange-Act-Assert)](#test-structure-arrange-act-assert)
- [테스트 이름 짓기 규칙](#test-naming-conventions)
- [자주 쓰는 단언](#common-assertions)
- [목(mock) 패턴](#mocking-patterns)
- [React/컴포넌트 테스트](#reactcomponent-testing)
- [API / 통합 테스트](#api--integration-testing)
- [E2E 테스트 (Playwright)](#e2e-testing-playwright)
- [테스트 안티패턴](#test-anti-patterns)

## 테스트 구조 (Arrange-Act-Assert)

```typescript
it('describes expected behavior', () => {
  // Arrange: 테스트 데이터와 사전 조건을 준비한다
  const input = { title: 'Test Task', priority: 'high' };

  // Act: 테스트 대상 동작을 수행한다
  const result = createTask(input);

  // Assert: 결과를 확인한다
  expect(result.title).toBe('Test Task');
  expect(result.priority).toBe('high');
  expect(result.status).toBe('pending');
});
```

## 테스트 이름 짓기 규칙

```typescript
// 패턴: [대상] [기대 동작] [조건]
describe('TaskService.createTask', () => {
  it('creates a task with default pending status', () => {});
  it('throws ValidationError when title is empty', () => {});
  it('trims whitespace from title', () => {});
  it('generates a unique ID for each task', () => {});
});
```

## 자주 쓰는 단언

```typescript
// 동등성
expect(result).toBe(expected);           // 엄격한 동등 (===)
expect(result).toEqual(expected);        // 깊은 동등 (객체/배열)
expect(result).toStrictEqual(expected);  // 깊은 동등 + 타입 일치

// 참/거짓
expect(result).toBeTruthy();
expect(result).toBeFalsy();
expect(result).toBeNull();
expect(result).toBeDefined();
expect(result).toBeUndefined();

// 숫자
expect(result).toBeGreaterThan(5);
expect(result).toBeLessThanOrEqual(10);
expect(result).toBeCloseTo(0.3, 5);      // 부동소수점

// 문자열
expect(result).toMatch(/pattern/);
expect(result).toContain('substring');

// 배열 / 객체
expect(array).toContain(item);
expect(array).toHaveLength(3);
expect(object).toHaveProperty('key', 'value');

// 오류
expect(() => fn()).toThrow();
expect(() => fn()).toThrow(ValidationError);
expect(() => fn()).toThrow('specific message');

// 비동기
await expect(asyncFn()).resolves.toBe(value);
await expect(asyncFn()).rejects.toThrow(Error);
```

## 목(mock) 패턴

### 목 함수

```typescript
const mockFn = jest.fn();
mockFn.mockReturnValue(42);
mockFn.mockResolvedValue({ data: 'test' });
mockFn.mockImplementation((x) => x * 2);

expect(mockFn).toHaveBeenCalled();
expect(mockFn).toHaveBeenCalledWith('arg1', 'arg2');
expect(mockFn).toHaveBeenCalledTimes(3);
```

### 목 모듈

```typescript
// 모듈 전체를 목으로 대체
jest.mock('./database', () => ({
  query: jest.fn().mockResolvedValue([{ id: 1, title: 'Test' }]),
}));

// 특정 export만 목으로 대체
jest.mock('./utils', () => ({
  ...jest.requireActual('./utils'),
  generateId: jest.fn().mockReturnValue('test-id'),
}));
```

### 경계에서만 목 사용

```
목으로 대체할 것:               목으로 대체하지 말 것:
├── 데이터베이스 호출           ├── 내부 유틸리티 함수
├── HTTP 요청                   ├── 비즈니스 로직
├── 파일 시스템 작업            ├── 데이터 변환
├── 외부 API 호출               ├── 검증 함수
└── 시간/날짜 (필요할 때)       └── 순수 함수
```

## React/컴포넌트 테스트

```tsx
import { render, screen, fireEvent, waitFor } from '@testing-library/react';

describe('TaskForm', () => {
  it('submits the form with entered data', async () => {
    const onSubmit = jest.fn();
    render(<TaskForm onSubmit={onSubmit} />);

    // 테스트 ID가 아니라 접근성 역할/레이블로 요소를 찾는다
    await screen.findByRole('textbox', { name: /title/i });
    fireEvent.change(screen.getByRole('textbox', { name: /title/i }), {
      target: { value: 'New Task' },
    });
    fireEvent.click(screen.getByRole('button', { name: /create/i }));

    await waitFor(() => {
      expect(onSubmit).toHaveBeenCalledWith({ title: 'New Task' });
    });
  });

  it('shows validation error for empty title', async () => {
    render(<TaskForm onSubmit={jest.fn()} />);

    fireEvent.click(screen.getByRole('button', { name: /create/i }));

    expect(await screen.findByText(/title is required/i)).toBeInTheDocument();
  });
});
```

## API / 통합 테스트

```typescript
import request from 'supertest';
import { app } from '../src/app';

describe('POST /api/tasks', () => {
  it('creates a task and returns 201', async () => {
    const response = await request(app)
      .post('/api/tasks')
      .send({ title: 'Test Task' })
      .set('Authorization', `Bearer ${testToken}`)
      .expect(201);

    expect(response.body).toMatchObject({
      id: expect.any(String),
      title: 'Test Task',
      status: 'pending',
    });
  });

  it('returns 422 for invalid input', async () => {
    const response = await request(app)
      .post('/api/tasks')
      .send({ title: '' })
      .set('Authorization', `Bearer ${testToken}`)
      .expect(422);

    expect(response.body.error.code).toBe('VALIDATION_ERROR');
  });

  it('returns 401 without authentication', async () => {
    await request(app)
      .post('/api/tasks')
      .send({ title: 'Test' })
      .expect(401);
  });
});
```

## E2E 테스트 (Playwright)

```typescript
import { test, expect } from '@playwright/test';

test('user can create and complete a task', async ({ page }) => {
  // 이동 후 인증
  await page.goto('/');
  await page.getByRole('textbox', { name: /email/i }).fill('test@example.com');
  await page.getByLabel(/password/i).fill('testpass123');
  await page.getByRole('button', { name: /log in/i }).click();

  // 작업 생성
  await page.getByRole('button', { name: /new task/i }).click();
  await page.getByRole('textbox', { name: /title/i }).fill('Buy groceries');
  await page.getByRole('button', { name: /create/i }).click();

  // 작업이 나타나는지 확인
  // listitem은 내용으로부터 접근 가능한 이름을 얻지 못하므로 텍스트로 필터링한다
  const task = page.getByRole('listitem').filter({ hasText: /buy groceries/i });
  await expect(task).toBeVisible();

  // 작업 완료 처리
  await task.getByRole('checkbox', { name: /complete buy groceries/i }).check();
  await expect(task).toHaveCSS('text-decoration-line', 'line-through');
});
```

## 테스트 안티패턴

| 안티패턴 | 문제 | 더 나은 접근 |
|---|---|---|
| 구현 세부 사항 테스트 | 리팩터링할 때마다 깨진다 | 입력/출력을 테스트한다 |
| 모든 것을 스냅샷으로 | 스냅샷 diff를 아무도 검토하지 않는다 | 구체적인 값을 단언한다 |
| 공유되는 가변 상태 | 테스트끼리 서로 오염시킨다 | 테스트마다 setup/teardown을 한다 |
| 서드파티 코드 테스트 | 시간 낭비이고 내 버그도 아니다 | 경계를 목으로 대체한다 |
| CI를 통과시키려고 테스트 건너뛰기 | 진짜 버그를 숨긴다 | 테스트를 고치거나 삭제한다 |
| `test.skip`을 영구적으로 사용 | 죽은 코드가 된다 | 제거하거나 고친다 |
| 지나치게 넓은 단언 | 회귀(regression)를 잡지 못한다 | 구체적으로 단언한다 |
| 비동기 오류 처리 누락 | 오류가 삼켜져 거짓 통과가 생긴다 | 비동기 테스트는 항상 `await`한다 |
