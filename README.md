# phone-battery-thinks

[![make.fun · u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/fikrichn/phone-battery-thinks/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/fikrichn/phone-battery-thinks/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

What would your phone say if the battery icon could talk back? This
little program lets a phone sitting at three percent deliver its
verdict in a single sentence: part complaint, part character study,
and entirely earned by an owner who packed a charger and then never
bothered to use it.

The script keeps that sentence in one constant, checks it stays
within two hundred characters on a single line with clean edges,
writes it to `/output/entry.txt` as UTF-8 with no trailing newline,
reads the file back to confirm an exact match, and prints the line.

## Run

```bash
python3 main.py
```

No dependencies, no arguments, no network — just Python 3 and one
very tired battery having its say.
