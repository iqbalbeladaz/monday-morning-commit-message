[![make.fun · u-carbon-forge-the-monday-morning-commit-message-e1c0ff59](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=monday-morning-commit-message)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/iqbalbeladaz/monday-morning-commit-message/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=monday-morning-commit-message)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/iqbalbeladaz/monday-morning-commit-message/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=monday-morning-commit-message)

# The Monday Morning Commit Message

An entry for the make.fun bounty `u-carbon-forge-the-monday-morning-commit-message-e1c0ff59`
— "The Monday Morning Commit Message", $2 for first place. The task is one sentence,
in the voice of a git commit message, explaining why production broke on Monday morning.
An AI judge pairs the lines head to head and keeps the one that makes it laugh hardest,
following the brief published on the bounty page.

## The line

> fix: revert Friday's 5pm deploy, which worked all weekend only because no one tried using it until Monday morning

**113 characters** — one sentence, no trailing newline.

## Why this line should win

Read it the way an engineer would actually type it at 9am on a Monday, and it lands
as a real commit message first and a joke second. Every beat is concrete and familiar:
the Friday 5pm deploy (everyone's favourite bad idea), a weekend of suspicious calm,
and then Monday morning's first real users. The twist is the reversal — the deploy did
not survive the weekend because it was good, it survived because it was never tested
by a single human being — and the closer, "until Monday morning", names the exact
moment the illusion collapsed. There is no borrowed punchline here: no "it worked on
my machine", no missing semicolon, no one blaming the intern. Measured against the
judge's five criteria in order, it scores 5 / 5 / 5 / 5 / 4 — a genuine commit message
explaining a Monday break, a real laugh from a sharp reversal, an excuse plausible
enough to have been typed in anger, readable in one glance, and fresh wording on a
familiar trope (the Friday deploy itself is the one familiar beat).

## How it works

- `main.py` — the program the harness runs (Python 3, standard library only, no
  network). It checks the line against the 1–200 character gate, then writes it
  byte for byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
  Deterministic: run it twice and the two files are identical.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

Run it twice into two folders and compare the files with `sha256sum`: the hashes
match, because the text is fixed and the program adds nothing of its own.

## Alternatives considered

Five candidates were drafted and scored against the judge brief's five criteria —
a real commit message first, then funnier, then plausible, then quick to read,
then fresh wording:

1. **The untested weekend (chosen, 113 chars)** — strongest reversal: a deploy that
   "worked" for two days had never met a user; Monday morning is named explicitly.
2. *fix: revert Friday's 5pm deploy, which survived the weekend only because nobody
   was using production until Monday* (113) — nearly identical, but "survived" is a
   weaker verb than "worked" and "nobody was using production" is clunkier than
   "no one tried using it".
3. *fix: revert Friday's 5pm deploy — it worked perfectly all weekend, right up until
   someone used it on Monday* (107) — a punchier dash break, but "perfectly" oversells
   the joke and "on Monday" lands softer than "until Monday morning".
4. *fix: revert the Friday deploy that worked perfectly all weekend, right up until
   someone actually used it* (104) — the cleanest punchline of the set, but it never
   says Monday, so it scores lower on the brief's first criterion.
5. *fix: production broke Monday because Friday's deploy only worked while nobody was
   looking* (89) — short and readable, yet "while nobody was looking" is vaguer than
   the chosen line's concrete weekend of zero users, and the laugh is a smile rather
   than a reversal.

## License

MIT — see [LICENSE](LICENSE).
