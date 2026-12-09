# LoginGuarded

TLC는 8개 상태와 11개 스텝에 도달했습니다. 차트는 7개 상태와 10개 화살표를 그립니다.
스텝 ThePasswordIsRight은(는) Session와 Tries를 동시에 바꿉니다.
스텝 ThePasswordIsWrong은(는) Session와 Tries를 동시에 바꿉니다.

## 성립하는 규칙
TypeOK, SignedInWhileLocked, NoDeadlock
