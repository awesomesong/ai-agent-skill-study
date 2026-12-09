# TypeGuard

TLC는 3개 상태와 2개 스텝에 도달했습니다. 차트는 3개 상태와 2개 화살표를 그립니다.
TLC가 종료 코드 76으로 그리기 실행을 멈췄으므로, 차트는 멈추기 전에 도달한 상태만 그립니다.

## TypeOK 위반
가장 짧은 경로는 2스텝입니다:
0. 0
1. Next: 1
2. Next: 2

## 검사하지 않은 규칙
NeedsTypeOK, NoDeadlock
TLC가 종료 코드 76으로 멈춰서 이 규칙들을 검사하기 전에 끝났습니다:
```
Error: Evaluating invariant NeedsTypeOK failed.
Attempted to apply tuple
<<"zero", "one">>
to integer 3 which is out of domain.
Error: The behavior up to this point is:
State 1: <Initial predicate>
x = 0

State 2: <Next line 6, col 9 to line 6, col 27 of module TypeGuard>
x = 1

State 3: <Next line 6, col 9 to line 6, col 27 of module TypeGuard>
x = 2
```
