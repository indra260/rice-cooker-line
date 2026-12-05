# What Your Rice Cooker Has Been Waiting to Say

[![make.fun competition](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.svg)](https://make.fun/c/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![rank](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/indra260/rice-cooker-line/rank.svg)](https://make.fun/c/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![reward](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/indra260/rice-cooker-line/reward.svg)](https://make.fun/c/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)

An entry for the make.fun competition
[What Your Rice Cooker Has Been Waiting to Say](https://make.fun/c/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143):
a program that writes one line to `/output/entry.txt` — what the
rice cooker would finally say after years on the counter watching
its person. The judge compares entries two at a time, and the
funniest lines share the $2 pool. Prize: $2, 5 places (1st $1);
closes 6 Dec 2026 23:15 WIB.

## The text

> Every night you scrape the burnt bottom and call it the best part. I burn it on purpose now. It is the only compliment I ever get.

130 characters, inside the 1–140 gate.

It was written against the judge's brief, in the brief's own order:

1. **The machine's own voice, after years of watching.** A patient
   machine with a long memory speaks, not the owner: "Every night
   you scrape the burnt bottom…"
2. **A real laugh.** The confession — the machine burns the rice on
   purpose — is the kind of line someone repeats to a friend the
   same day.
3. **One small, specific detail.** Scraping the burnt bottom and
   calling it the best part: exactly the sort of nightly ritual a
   machine on the counter would notice, night after night.
4. **The turn is saved for the last few words.** "I burn it on
   purpose now" ambushes the reader; the final sentence explains
   why, and lands the joke.
5. **Reads cleanly aloud.** Short sentences, plain words, nothing
   padded — every word pulls weight.

## Layout

- `main.py` — the entrypoint (Python 3, standard library only). It
  writes the text to `/output/entry.txt`, deterministically: no
  network, no randomness, no environment reads, byte-identical on
  every run. It self-checks the 1–140 character gate and verifies
  by read-back that what landed on disk is exactly the entry.
- `CANDIDATES.md` — the 10 candidates written for this bounty and
  the blind duel that picked the winner.
- `LICENSE` — MIT

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

The program prints the output path, character count, byte count and
sha256 of what it wrote, and exits non-zero if the text ever fell
outside the competition's 1–140 character gate.
