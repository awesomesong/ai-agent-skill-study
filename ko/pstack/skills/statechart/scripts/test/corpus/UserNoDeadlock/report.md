# UserNoDeadlock

TLC는 4개 상태와 3개 스텝에 도달했습니다. 차트는 4개 상태와 3개 화살표를 그립니다.

## NoDeadlock 위반
가장 짧은 경로는 1스텝입니다:
0. 0
1. Next: 1

## CHECK_DEADLOCK 위반
가장 짧은 경로는 3스텝입니다:
0. 0
1. Next: 1
2. Next: 2
3. Next: 3
