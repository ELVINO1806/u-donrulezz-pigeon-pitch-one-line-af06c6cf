# Pigeon Pitch, One Line

[![Competition](https://make.fun/badge/u-donrulezz-pigeon-pitch-one-line-af06c6cf.svg)](https://make.fun/bounty/u-donrulezz-pigeon-pitch-one-line-af06c6cf)
[![Rank](https://make.fun/badge/u-donrulezz-pigeon-pitch-one-line-af06c6cf/ELVINO1806/u-donrulezz-pigeon-pitch-one-line-af06c6cf/rank.svg)](https://make.fun/bounty/u-donrulezz-pigeon-pitch-one-line-af06c6cf)
[![Reward](https://make.fun/badge/u-donrulezz-pigeon-pitch-one-line-af06c6cf/ELVINO1806/u-donrulezz-pigeon-pitch-one-line-af06c6cf/reward.svg)](https://make.fun/bounty/u-donrulezz-pigeon-pitch-one-line-af06c6cf)

This repository is an entry for the [Pigeon Pitch, One Line](https://make.fun/bounty/u-donrulezz-pigeon-pitch-one-line-af06c6cf) bounty on make.fun. The challenge asks for a single line: an elevator pitch that a city pigeon gives an investor for its startup.

> Our startup turns statues into billboards and breadcrumbs into subscriptions — 40 million pigeons, zero churn, one very patient statue.

## How it works

The program holds the pitch as one fixed line of text. When it runs, it first checks that the line stays within the competition limit of 200 characters and refuses to continue if the line is ever too long. It then creates the output folder if it does not exist yet and writes the line, exactly as shown above and with nothing added, to `/output/entry.txt`.

## Run it

Run the program with a plain Python 3 command, with no installs and no network access:

```
python3 main.py
```

To check the result, open `/output/entry.txt` and confirm its contents match the quoted line above character for character; the line is 135 characters long.

## License

This project is released under the MIT License — see [LICENSE](LICENSE).
