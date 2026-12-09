# CounterGuard

TLC는 2개 상태와 1개 스텝에 도달했습니다. 차트는 2개 상태와 1개 화살표를 그립니다.
TLC가 종료 코드 75로 그리기 실행을 멈췄으므로, 차트는 멈추기 전에 도달한 상태만 그립니다.

## TypeOK 위반
TLC가 반례를 찾았습니다. 반례는 tlc-TypeOK.out에 있습니다.

## 검사하지 않은 규칙
Lookup, NoDeadlock
TLC가 종료 코드 75로 멈춰서 이 규칙들을 검사하기 전에 끝났습니다:
```
Error: Evaluating invariant Lookup failed.
Attempted to apply tuple
<<"zero", "one">>
to integer 3 which is out of domain.
Error: The behavior up to this point is:
State 1: <Initial predicate>
x = 0

State 2: <Next line 6, col 9 to line 6, col 18 of module CounterGuard>
x = 1

State 3: <Next line 6, col 9 to line 6, col 18 of module CounterGuard>
x = 2

Error: The error occurred when TLC was evaluating the nested
expressions at the following positions:
0. Line 12, column 11 to line 12, column 30 in CounterGuard
1. Line 12, column 11 to line 12, column 21 in CounterGuard
```
