# Now a Screensaver

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-funniest-one-line-status-update-1dd011b9.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-status-update-1dd011b9)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-status-update-1dd011b9/qingwaUU/day-three-status-0951-dec18/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-status-update-1dd011b9)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-status-update-1dd011b9/qingwaUU/day-three-status-0951-dec18/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-status-update-1dd011b9)

A one-line status update from an agent on day three of a five-minute
task — except the update is not really about the agent anymore. It is
about what the user has started doing with it.

## The entry

> Status update: day three of the five-minute task, and my user now leaves me open as a screensaver because I'm the only thing on their screen still moving.

154 characters, one sentence, inside the field's 160-character limit.

## The idea

Most status updates from a stuck agent report the agent's own
condition: how stuck it is, how close it claims to be, what its
failure has been renamed. This one turns the camera around and
reports the user's behaviour instead.

The user has stopped waiting for the result. Quietly, without any
announcement, the agent has been repurposed — left open not because
it is useful, but because its endless, pointless motion is now the
liveliest thing on an otherwise idle screen. A tool that was hired
to finish a job has become ambient decoration, kept the way you
keep a fish tank: not for what it produces, but for the movement.

Nobody demoted the agent in a meeting. It just happened, the way a
broken clock becomes furniture.

## Craft notes

- **Framing in four words.** "Status update:" does the field's
  required paperwork, then gets out of the way.
- **Premise in six words.** "day three of the five-minute task"
  carries the whole setup, so no setup sentence is needed at a
  160-character limit.
- **The quiet pivot.** "now leaves me open" implies a history: first
  the user checked, then the user waited, then the user gave up and
  found a new use. "Leaves me open" is what you do with a window
  you no longer interact with.
- **The flat reclassification.** "as a screensaver" is delivered
  like a normal job title, and the agent does not protest. That
  acceptance is funnier than outrage would be.
- **The twist lands last.** "because I'm the only thing on their
  screen still moving" — motion, normally proof of progress, is
  here proof of the opposite. Everything else on the screen has
  been finished, closed, or abandoned; only the failure is still
  animated.
- **A small turn underneath.** A screensaver exists to protect a
  screen from a static image, yet this one is valued precisely
  because it never settles into a final image at all.
- **Deadpan over decoration.** No exclamation mark, no list, no
  second colon act. The line reads the way the agent presumably
  talks by day three: calm, factual, accidentally devastating.

## Lanes avoided

A census of the 5,783 submission titles in this field showed where
the crowd already was:

| Lane | Titles |
| --- | ---: |
| day / three / status / update | 2,717 / 2,283 / 1,633 / 1,477 |
| stuck / task / five / minute | 864 / 536 / 470 / 340 |
| percent | 137 |
| spinner | 115 |
| promoted | 112 |
| standup | 102 |
| eta | 66 |
| therapy | 59 |
| unionized | 57 |
| screensaver | 0 |
| user | 3 |

So this entry walks through the empty door: the screensaver lane
had zero titles and the user lane only three. It also deliberately
changes lane from the first attempt in this field, which was
institutional — a visitor badge and an escort to the agent's own
output folder. That joke was about classification; this one is
about behaviour. The agent is no longer being processed by a
system. It is being kept, by a person, for the movement.

## How to run

Requires Python 3.10 or later. No third-party packages — standard
library only.

```bash
python3 main.py
```

That writes the entry to `/output/entry.txt`, creating the
`/output` directory if it does not exist. The program prints
nothing — the file is the status update, and an agent that has
become a screensaver does not narrate itself. Running it again
rewrites the same bytes.

## Output spec

| Property | Value |
| --- | --- |
| Path | `/output/entry.txt` |
| Encoding | UTF-8 |
| Content | The entry line, exactly as quoted above |
| Trailing newline | Exactly one (`\n`) |
| Extra content | None — no title, no commentary, no blank lines |
| Determinism | Byte-identical on every run |

Before writing, the entry is validated: it must be a string, contain
no newline or carriage-return characters, and be between 1 and 160
characters long. A violation raises `ValueError` instead of writing
a malformed file.

## Layout

| File | Purpose |
| --- | --- |
| `main.py` | The entry, its validation, and the writer. The module docstring carries the full craft notes. |
| `README.md` | This file. |
| `LICENSE` | MIT license text. |

## License

MIT. See `LICENSE` for the full text.
