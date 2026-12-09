---
name: typescript-best-practices
description: TypeScript 모범 사례. .ts 또는 .tsx 파일을 읽거나 편집할 때 사용합니다.
paths: ["**/*.ts", "**/*.tsx"]
disable-model-invocation: true
---

# TypeScript 모범 사례

먼저 **type-system-discipline** 원칙 스킬을 적용하십시오.

| 규칙 | 요약 |
|------|---------|
| 판별 유니온(Discriminated unions) | 불가능한 상태를 표현할 수 없도록 `kind` 리터럴 판별자로 변형(variant)을 모델링합니다. 선택적 필드 꾸러미는 쓰지 않습니다. |
| 브랜드 타입(Branded types) | 원시 값이 뒤섞이지 않도록 `& { readonly __brand: "X" }`로 브랜드를 붙입니다. 경계에서 한 번 검증합니다. 브랜드는 검증하는 타입 가드(`input is AgentId`)에서 나오며 `as`에서는 절대 나오지 않습니다. |
| 구성적 모델링(Constructive modeling) | 잘못된 값을 만들 수 없도록 형태를 구성합니다. 비어 있지 않음은 `[T, ...T[]]`, 짝수 길이는 `[T, T][]`, 범위는 `start`와 `duration`으로. 런타임 가드도, 정제 타입(refinement type)에 대한 희망도 아닙니다. |
| 가장 단순한 전체 타입(Simplest total type) | `T[]`에 대한 모든 연산이 전체 함수로 유지되는 동안은 `T[]`를 씁니다. 느슨한 타입이 `!`, 캐스트, "일어나선 안 되는" throw를 강제하는 곳에서만 `NonEmpty<T>`로 강화합니다. |
| `any`보다 `unknown` | 외부 데이터는 `unknown`입니다. |
| 가드보다 스키마 | 속성별 타입 가드를 손으로 쓰기 전에, 저장소의 런타임 스키마 라이브러리를 쓰고 `z.infer` 같은 방식으로 스키마에서 타입을 추론합니다. |
| `as` 캐스트 금지 | 모든 `as`는 런타임 크래시를 기다리는 것입니다. 검증 후에만 캐스트합니다. |
| 좁히기 위계(Narrowing hierarchy) | 판별자 switch > `in` 연산자 > `typeof`/`instanceof` > 사용자 정의 타입 가드 > `as`. |
| 타입 가드 | 주장을 실제로 검증해야 합니다. 거짓말하는 가드는 `as`보다 나쁜데, 안전하다고 말하는 이름 뒤에 버그가 숨기 때문입니다. 이름은 `isX`나 `hasX`로 짓습니다. |
| 완전성 검사(Exhaustiveness) | default 분기에 `const _exhaustive: never = x;`를 인라인으로 넣어, 새 변형이 추가되면 컴파일러가 오류를 내게 합니다. |
| `as`보다 `satisfies` | 리터럴 타입을 넓히지 않고 값을 검증합니다. |
| 경계 검증 | 데이터가 들어오는 곳에서, 이름 붙은 도메인 타입으로 파싱합니다. `Record<string, unknown>`(어떤 표기든)은 그 파싱에서 멈춥니다. 내부에서는 타입을 신뢰합니다. **boundary-discipline** 원칙 스킬을 보십시오. |
| 스키마 파생 타입 | 새 인터페이스를 선언하기 전에 `Pick`/`Omit`/`Parameters`/`ReturnType`/`Awaited`/`typeof`를 먼저 활용합니다. |
| 객체 인수 | 위치 인수가 아니라 객체를 전달해, 인수 순서가 스스로 설명이 되게 합니다. 핫 패스(프레임별 렌더, 토크나이저, 파서)에서는 생략합니다. |
| 실제 테스트 | 실행할 수 있는 것을 목으로 대체하지 마십시오. 누수/폐기 가능(disposable) 검사가 있는 프레임워크의 실제 테스트 기본 요소를 선호하고, UI는 실행 중인 빌드에서 검증합니다. 로컬에서 실행할 수 없는 것만 목으로 대체합니다. |
| 구조화된 텔레메트리 | id만으로 디버깅할 수 있을 만큼 충분한 컨텍스트를 담은 구조화된 로거 진단을 선호합니다. 출시되는 코드에 `console.log`는 쓰지 않습니다. |

예시: `references/patterns.md`.
