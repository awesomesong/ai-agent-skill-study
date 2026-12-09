# CounterInstance

TLC는 3개 상태와 3개 스텝에 도달했습니다. 차트는 3개 상태와 3개 화살표를 그립니다.

## ReachesThree 위반
TLC의 반례는 tlc-ReachesThree.out에 있습니다. 3스텝입니다:
0. 0
1. C!Up: 1
2. C!Up: 2
3. C!Back: 1
실행은 "1"과 "2"를 영원히 반복합니다.

## 성립하는 규칙
NoDeadlock
