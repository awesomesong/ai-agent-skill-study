# DieHard

TLC는 16개 상태와 96개 스텝에 도달했습니다. 차트는 16개 상태와 58개 화살표를 그립니다.
차트는 한 차트 상태 안에 머무르는 스텝 38개를 그리지 않습니다.

## NotSolved 위반
가장 짧은 경로는 6스텝입니다:
0. big=0 small=0
1. FillBig: big=5 small=0
2. BigToSmall: big=2 small=3
3. EmptySmall: big=2 small=0
4. BigToSmall: big=0 small=2
5. FillBig: big=5 small=2
6. BigToSmall: big=4 small=3

## 성립하는 규칙
TypeOK, NoDeadlock
