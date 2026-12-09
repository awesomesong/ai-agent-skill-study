# MediaPlayerProps

TLC는 12개 상태와 64개 스텝에 도달했습니다. 차트는 7개 상태와 13개 화살표를 그립니다.
스텝 a call comes in은(는) Playback와 Volume를 동시에 바꿉니다.
스텝 the track ends은(는) Playback와 Volume를 동시에 바꿉니다.
스텝 you press stop은(는) Playback와 Volume를 동시에 바꿉니다.

## EventuallyPlays 위반
TLC의 반례는 tlc-EventuallyPlays.out에 있습니다. 0스텝입니다:
0. Playback Stopped, Volume Normal volume
실행은 "Playback Stopped, Volume Normal volume"에서 영원히 멈춥니다.

## QuietWhenStopped 위반
TLC의 반례는 tlc-QuietWhenStopped.out에 있습니다. 1스텝입니다:
0. Playback Stopped, Volume Normal volume
1. you turn it up: Playback Stopped, Volume Loud

## 성립하는 규칙
TypeOK, NoDeadlock, EventuallyStops, StaysTyped
