# TwoPhaseFixed

TLC는 56개 상태와 142개 스텝에 도달했습니다. 차트는 10개 상태와 12개 화살표를 그립니다.
차트는 한 차트 상태 안에 머무르는 스텝 45개를 그리지 않습니다.
스텝 RMPrepare은(는) r1와 r2 중 하나만 한 번에 바꿉니다.
스텝 RMChooseToAbort은(는) r1와 r2 중 하나만 한 번에 바꿉니다.
스텝 RMRcvAbortMsg은(는) r1와 r2 중 하나만 한 번에 바꿉니다.
스텝 RMRcvCommitMsg은(는) r1와 r2 중 하나만 한 번에 바꿉니다.

## 성립하는 규칙
TPTypeOK, TCConsistent, NoDeadlock
