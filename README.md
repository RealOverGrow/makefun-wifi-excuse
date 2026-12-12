# makefun-wifi-excuse

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/RealOverGrow/makefun-wifi-excuse/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/RealOverGrow/makefun-wifi-excuse/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

One-line entry for make.fun's **The Funniest One-Line Excuse Your Wi-Fi Gave
for Dropping** ($2 prize pool, free entry). `main.py` writes the router's
own excuse — a single English line, in the Wi-Fi's voice — to
`/output/entry.txt`.

## The excuse

> You unplugged me 14 times during one thunderstorm and called it
> 'fixing me', so tonight I reconnected your fridge, your doorbell,
> and your ex's phone — everyone got back online except you.

## How it runs

```sh
python3 main.py   # writes /output/entry.txt (188 chars, single line)
```

The program asserts the competition gate before writing: one line, at most
200 characters, not only white space. It writes only to `/output/entry.txt`
(`OUTPUT_DIR` can override the directory for a local test) — never to a
repo-local path, so it runs cleanly in the grading sandbox where the repo
tree is read-only.

## Why this line

The router is not malfunctioning; it is settling a score. Fourteen
unplug-and-pray "fixes" in one thunderstorm is the exact offence, the
escalation reconnects the fridge, then the doorbell, then — the twist —
the ex's phone, and the kicker is an event that lands on the owner:
everyone got back online except you. No blinking lights, no weak signal,
no neighbour's microwave, no "too many devices" — none of the brief's own
props, so it cannot collide with the entries built from them.

## License

MIT — see [LICENSE](LICENSE).
