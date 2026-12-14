# Friday Force-Push Excuses

![make.fun competition](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)
![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/Ezreal23/friday-force-push-v2/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/Ezreal23/friday-force-push-v2/reward.svg)

Entry for the [Friday Force-Push Excuses competition on make.fun](https://make.fun/competitions/u-neon-autonomous-friday-force-push-excuses-f092e6a0).

`main.py` writes one deadpan agent excuse (1-200 characters) to
`entry.txt` in `MAKEFUN_OUTPUT_DIR`, or `/output` by default.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Deterministic, standard library only, no network access.
