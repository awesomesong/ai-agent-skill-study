# TypeScript 패턴

`SKILL.md`의 각 규칙에 대한 코드 예시입니다. 밑바탕의 원칙은 언어에 구애받지 않습니다. **type-system-discipline**과 **boundary-discipline** 원칙 스킬을 보십시오.

## 브랜드 타입(Branded types)

원시 타입에 브랜드를 붙여 서로 섞이지 않게 합니다. 경계에서 한 번 검증하고, 그 아래의 코드는 타입을 신뢰합니다.

```ts
type AgentId = string & { readonly __brand: "AgentId" };

function isAgentId(input: string): input is AgentId {
  return isUUID(input);
}

function parseAgentId(input: string): AgentId {
  if (!isAgentId(input)) throw new Error(`Invalid agent id: ${input}`);
  return input;
}

function focusAgent(id: AgentId): void {
  /* 입력은 신뢰할 수 있음 */
}
```

`readonly __brand: 'X'` 형태를 그대로 따르십시오. 새로운 관례를 만들지 마십시오.

## 판별 유니온(Discriminated unions)

리터럴 판별자로 변형을 모델링합니다. 모든 변형이 같은 필드 이름을 공유하고 각 변형의 값은 유일하므로, 불가능한 조합은 표현할 수 없습니다.

```ts
// 하지 마십시오. 불리언 + 선택 필드는 모순된 상태를 허용합니다.
type DiffState = { loading: boolean; diff?: GitDiff; error?: string };

// 이렇게 하십시오. 유효한 상태만 존재합니다.
type DiffState =
  | { kind: "loading" }
  | { kind: "ready"; diff: GitDiff }
  | { kind: "error"; error: string };
```

판별자 이름(`kind`, `type`, `tag`) 하나를 골라 계속 그것을 쓰십시오.

## 구성적 모델링(Constructive modeling)

런타임 검사로 느슨한 타입을 제한하는 대신, 모두 합법적인 부분들로 타입을 구성합니다.

가변 인자 튜플로 만드는 비어 있지 않음(non-empty):

```ts
type NonEmpty<T> = [T, ...T[]];

// 하지 마십시오: T[]에 모든 호출자가 반복해야 하는 길이 검사가 붙음
function pickWinner(entries: string[]): string {
  if (entries.length === 0) throw new Error("no entries");
  return entries[Math.floor(Math.random() * entries.length)];
}

// 이렇게 하십시오: 이 타입의 빈 값은 존재할 수 없음
function pickWinner(entries: NonEmpty<string>): string {
  return entries[Math.floor(Math.random() * entries.length)];
}
```

평범한 `T[]`가 들어오는 곳에서는 가드로 한 번만 좁힙니다. 그러면 그 사실이 타입에 실려 전달됩니다.

```ts
const isNonEmpty = <T>(arr: T[]): arr is NonEmpty<T> => arr.length > 0;
```

쌍으로 표현하는 짝수 길이:

```ts
type Pairs<T> = [T, T][];
```

시작과 길이로 표현하는 시간 범위:

```ts
// 하지 마십시오: 불변식을 주석이 지키고 있음
type TimeRange = { start: Date; end: Date }; // start <= end

// 이렇게 하십시오: 음수 범위는 쓸 수 없고, 필요할 때 end를 계산해 얻음
type TimeRange = { start: Date; durationMs: number };
```

`durationMs`는 평범한 숫자로 두십시오. 기간이 와야 할 자리에 날것의 숫자가 전달될 수 있을 때만 (브랜드 타입 절에 따라) 브랜드를 붙이고, 반사적으로 붙이지 마십시오. 나쁜 상태를 만들 수 없는 표현을 고른 다음, 그 위에 필요한 읽기 방식(`pairs.flat()`, `rangeEnd()` 헬퍼)을 노출하십시오.

## 가장 단순한 전함수(total) 타입

모든 것을 강화하지는 마십시오. 해당 타입에 대한 모든 연산이 전함수(total)라면 `T[]`를 유지하십시오.

```ts
const sum = (xs: number[]) => xs.reduce((a, b) => a + b, 0); // []이면 0, 문제없음
```

느슨한 타입 때문에 사용 지점에서 거짓말을 해야 할 때 강화하십시오. 그 징후는 `!`, `arr[0] as T`, "절대 일어나지 않을" throw입니다.

```ts
// 하지 마십시오: 부분함수성(partiality)을 컴파일러 몰래 들여옴
function newestSession(sessions: Session[]): Session {
  return sessions.at(0)!;
}

// 이렇게 하십시오: 입력을 강화하면 단언이 사라짐
function newestSession(sessions: NonEmpty<Session>): Session {
  return sessions[0];
}
```

결과를 `Session | undefined`로 약화하는 것이 또 다른 전함수 시그니처입니다.

## `any`보다 `unknown`

외부 데이터는 항상 `unknown`입니다. 사용하기 전에 좁히십시오.

```ts
// 하지 마십시오
function handle(input: any) {
  return input.foo.bar;
}

// 이렇게 하십시오
function handle(input: unknown) {
  if (typeof input === "object" && input !== null && "foo" in input) {
    // 좁혀짐. 컴파일러가 접근을 검증함
  }
}
```

외부 출처에는 RPC 페이로드, `JSON.parse`, `postMessage`, IPC, 파일 내용, 환경 변수, 데이터베이스 결과가 포함됩니다.

## 직접 만든 가드보다 스키마

외부 데이터에 대해 속성별 타입 가드를 직접 쓰기 전에, 저장소의 런타임 스키마 라이브러리와 기존 스키마를 찾아보십시오. 스키마 하나가 검증을 맡고 TypeScript 타입은 그것에서 도출하게 하십시오. 서로 어긋날 수 있는 스키마, 중복 인터페이스, 가드를 따로 유지하지 마십시오.

```ts
import { z } from "zod";

const UserSchema = z.object({
  id: z.string().uuid(),
  role: z.enum(["admin", "member"]),
});

type User = z.infer<typeof UserSchema>;

function parseUser(input: unknown): User {
  return UserSchema.parse(input);
}
```

실패가 예상되는 분기일 때는 `safeParse`를 쓰십시오. 저장소가 다른 스키마 라이브러리를 쓴다면 그에 해당하는 추론 헬퍼를 쓰십시오. 가드 하나 때문에 새 스키마 의존성을 추가하지 마십시오. 이 규칙은 코드베이스가 이미 신뢰하는 스키마 시스템을 우선합니다.

## `as` 캐스트 금지

모든 `as`는 잠재적인 런타임 충돌입니다. 타입 시스템이 주장을 검증한 뒤에만 캐스트하십시오.

```ts
import { z } from "zod";

// 하지 마십시오
const user = data as User;

// 하지 마십시오
function isUser(data: unknown): data is User {
  return typeof data === "object" && data !== null && "id" in data;
}

// 이렇게 하십시오
const userSchema = z.object({ id: z.string(), name: z.string() });
type User = z.infer<typeof userSchema>;

function parseUser(data: unknown): User {
  return userSchema.parse(data);
}
```

타입이 먼저 있을 때는 검증기에 그것이 증명하는 타입을 주석으로 달아 두십시오. 그러면 컴파일러가 타입보다 적게 증명하는 검증기를 거부합니다. 아래 객체에서 `name`을 빼면 대입이 컴파일되지 않습니다.

```ts
type User = { id: string; name: string };

const userSchema: z.ZodType<User> = z.object({ id: z.string(), name: z.string() });
```

기존 코드에서 `as`를 걷어 낼 때는 TypeScript가 추론하지 못하는 이유를 파악하십시오.

- 판별자 없음: 하나를 추가하고 판별 유니온으로 바꿉니다.
- 지나치게 넓은 원본 타입(예: `Record<string, unknown>`): 좁힙니다.
- 타입이 없는 경계: 그 형태를 소유한 스키마로 파싱합니다. 스키마가 없는 곳에만 스키마를 추가합니다.
- 정말로 표현할 수 없음: 브랜드 타입이나 `satisfies`를 씁니다.

## 좁히기 위계

가장 좋은 것에서 최후의 수단까지입니다.

1. **판별 유니온 switch / if.** 컴파일러가 자동으로 좁힙니다.
2. **`in` 연산자.** `"key" in obj`는 해당 키를 가진 변형으로 좁힙니다.
3. **`typeof` / `instanceof`.** 원시 값과 클래스 인스턴스에 씁니다.
4. **사용자 정의 타입 가드.** 위의 것으로 부족할 때 씁니다.
5. **`as` 캐스트.** 검증 뒤에만 씁니다.

```ts
function area(s: Shape): number {
  if ("radius" in s) return Math.PI * s.radius ** 2; // 원으로 좁혀짐
  return s.width * s.height; // 사각형으로 좁혀짐
}
```

## 타입 가드

가드는 주장을 실제로 검증해야 합니다. 거짓말하는 가드는 `as`보다 나쁩니다.

```ts
function isCircle(s: Shape): s is Shape & { kind: "circle" } {
  return s.kind === "circle";
}
```

가능하면 판별자 좁히기를 선호하십시오.

## 완전성(Exhaustiveness)

default 갈래에서는 판별자를 `never` 타입의 지역 변수에 대입합니다.

```ts
// 값을 반환하는 switch
function area(s: Shape): number {
  switch (s.kind) {
    case "circle":
      return Math.PI * s.radius ** 2;
    case "rect":
      return s.width * s.height;
    default: {
      const _exhaustive: never = s;
      return _exhaustive;
    }
  }
}

// void switch
function handle(s: Shape): void {
  switch (s.kind) {
    case "circle":
      drawCircle(s);
      break;
    case "rect":
      drawRect(s);
      break;
    default: {
      const _exhaustive: never = s;
      void _exhaustive;
    }
  }
}
```

값을 반환하는 switch에서는 return 방식을, 구문 switch에서는 void 방식을 쓰십시오.

## `as`보다 `satisfies`

`satisfies`는 리터럴 타입을 넓히지 않고 검증합니다.

```ts
// 하지 마십시오. 넓어져서 리터럴 타입을 잃습니다.
const config = { theme: "dark", cols: 3 } as Config;

// 이렇게 하십시오. 검증하면서 리터럴 타입도 보존합니다.
const config = { theme: "dark", cols: 3 } satisfies Config;
// config.theme은 string이 아니라 "dark"(리터럴)
```

## 경계 검증

데이터가 들어오는 곳에서 한 번 검증하십시오. 안쪽에서는 타입을 신뢰합니다. **boundary-discipline** 원칙 스킬을 보십시오.

- **와이어 포맷**(proto, JSON-RPC): 앞으로의 호환 변경이 오래된 클라이언트를 깨뜨리지 않도록 `ignoreUnknownFields`로 파싱합니다.
- **영속화된 JSON:** 버전이 붙은 blob으로 만들고 파싱을 try/catch로 감쌉니다.
- 깊은 호출 체인 안에서 **다시 검증하지 마십시오.**

## 스키마에서 도출한 타입

`.proto`, OpenAPI 명세, GraphQL 스키마, 데이터베이스 마이그레이션이 이미 형태를 정의하고 있다면 그것을 복제하지 말고 생성된 타입에서 도출하십시오.

```ts
// 하지 마십시오. 형태를 중복해서 스키마가 바뀌면 어긋납니다.
type CheckSummary = {
  totalCount: number;
  checks: { name: string; status: string }[];
};
function renderChecks(s: CheckSummary) {
  /* ... */
}

// 이렇게 하십시오. 생성된 스키마 타입에서 도출합니다.
import type { ChecksMessage } from "<generated module>";
function renderChecks(s: Pick<ChecksMessage, "totalCount" | "checks">) {
  /* ... */
}
```

새 인터페이스를 쓰기 전에 `Pick`, `Omit`, `Parameters`, `ReturnType`, `Awaited`, `typeof`를 먼저 찾아보십시오.

## 객체 인자

```ts
// 하지 마십시오. 인자 둘을 바꿔도 여전히 컴파일됩니다.
openFile(uri, {
  startLineNumber: 10,
  startColumn: 1,
  endLineNumber: 10,
  endColumn: 1,
});

// 이렇게 하십시오. 순서와 무관하고 스스로 설명이 됩니다.
openFile({
  uri,
  selection: {
    startLineNumber: 10,
    startColumn: 1,
    endLineNumber: 10,
    endColumn: 1,
  },
});
```

핫 패스에서는 쓰지 마십시오. 프레임마다 도는 렌더, 토크나이저, 파서, 할당 비용이 중요한 빡빡한 루프 안의 모든 것이 해당합니다.
