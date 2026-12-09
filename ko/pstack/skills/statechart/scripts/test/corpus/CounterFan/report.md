# CounterFan

TLC는 25개 상태와 36개 스텝에 도달했습니다. 차트는 25개 상태와 36개 화살표를 그립니다.

## NotDone 위반
가장 짧은 경로는 2스텝입니다:
0. done=FALSE x=0
1. Pick: done=FALSE x=1
2. Finish: done=TRUE x=1

## 성립하는 규칙
NoDeadlock
