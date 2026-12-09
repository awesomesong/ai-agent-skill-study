# LoginParallel

TLC는 12개 상태와 29개 스텝에 도달했습니다. 차트는 7개 상태와 10개 화살표를 그립니다.
스텝 ThePasswordIsWrong은(는) Session와 Tries를 동시에 바꿉니다.
스텝 ThePasswordIsRight은(는) Session와 Tries를 동시에 바꿉니다.

## SignedInWhileLocked 위반
가장 짧은 경로는 5스텝입니다:
0. Session Signed out, Tries No wrong tries
1. ThePasswordIsWrong: Session Signed out, Tries 1 wrong try
2. ThePasswordIsWrong: Session Signed out, Tries 2 wrong tries
3. ThePasswordIsWrong: Session Signed out, Tries Locked out
4. YouSubmitAPassword: Session Checking the password, Tries Locked out
5. ThePasswordIsRight: Session Signed in, Tries Locked out

## 성립하는 규칙
TypeOK, NoDeadlock
