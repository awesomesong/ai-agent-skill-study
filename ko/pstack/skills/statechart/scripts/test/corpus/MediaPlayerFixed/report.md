# MediaPlayerFixed

TLC는 11개 상태와 57개 스텝에 도달했습니다. 차트는 7개 상태와 13개 화살표를 그립니다.
스텝 a call comes in은(는) Playback와 Volume를 동시에 바꿉니다.
스텝 you press stop은(는) Playback와 Volume를 동시에 바꿉니다.
스텝 the track ends은(는) Playback와 Volume를 동시에 바꿉니다.

## 성립하는 규칙
TypeOK, LoudWhenStopped, NoDeadlock
