[![make.fun · u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/Reminwither/makefun-error-message/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/Reminwither/makefun-error-message/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

# Funniest Error Message for Real Life Wins

This repository is an entry for the make.fun bounty at
https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.

The submission is a single deadpan error message for an everyday problem:

> Error 410: Leftover pizza gone — someone ate it at midnight and left the empty box as evidence.

HTTP `410 Gone` literally means a resource is permanently gone, which is
exactly what happened to the pizza, so the realistic status code feeds the
joke rather than decorating it. The line is one sentence of 18 words and saves
its kicker for the very end ("left the empty box as evidence").

Run `python3 main.py` to write the entry text to `entry.txt` (the
`MAKEFUN_OUTPUT_DIR` environment variable overrides the output directory; it
defaults to `/output`).

## Selection reasoning

Five candidates were drafted and scored against the judge brief in order:
everyday problem, joke lands on first read, realistic and deadpan error code
that feeds the joke, tight with the punchline late, good-natured. A 418 alarm
entry was weaker (418 reads as a joke, not a status); a 404 laundry-chair and a
404 keys entry were recognizable but either overwrought ("hostage") or a
well-worn trope; a 401 password entry leaned on a known "changed its mind" gag.
The 410 pizza line won because the code matches the problem exactly, the
recognition is instant, and the closing image is fresh and deadpan. Full
scoring is in [SELECTION.md](SELECTION.md).
