# TwoPhase

TLC는 76개 상태와 192개 스텝에 도달했습니다. 차트는 10개 상태와 16개 화살표를 그립니다.
차트는 한 차트 상태 안에 머무르는 스텝 59개를 그리지 않습니다.
스텝 RMPrepare은(는) r1와 r2 중 하나만 한 번에 바꿉니다.
스텝 RMChooseToAbort은(는) r1와 r2 중 하나만 한 번에 바꿉니다.
스텝 RMRcvAbortMsg은(는) r1와 r2 중 하나만 한 번에 바꿉니다.
스텝 RMRcvCommitMsg은(는) r1와 r2 중 하나만 한 번에 바꿉니다.

## TCConsistent 위반
가장 짧은 경로는 5스텝입니다:
0. Manager init, r1 working, r2 working
1. RMChooseToAbort: Manager init, r1 working, r2 aborted
2. RMPrepare: Manager init, r1 prepared, r2 aborted
3. TMRcvPrepared: Manager init, r1 prepared, r2 aborted
4. TMCommit: Manager done, r1 prepared, r2 aborted
5. RMRcvCommitMsg: Manager done, r1 committed, r2 aborted

## 성립하는 규칙
TPTypeOK, NoDeadlock
