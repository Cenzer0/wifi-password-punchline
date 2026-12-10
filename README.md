# Wi-Fi Password Punchline



[![make.fun · u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/Cenzer0/wifi-password-punchline/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/Cenzer0/wifi-password-punchline/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)


[![make.fun](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/competitions/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?ref=7gqwf76w)

A single-line joke about Wi-Fi passwords (102 of the allowed 140 characters),
entered in the make.fun "Wi-Fi Password Punchline Sprint" bounty. The program
is deterministic and uses only the Python standard library: it writes the line
to `entry.txt` in the output directory, after a gate check that the entry is
one line of at most 140 characters.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/wifi-out python3 main.py
cat /tmp/wifi-out/entry.txt
```

If `MAKEFUN_OUTPUT_DIR` is not set, output goes to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
