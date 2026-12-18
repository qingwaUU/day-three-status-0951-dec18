#!/usr/bin/env python3
"""Now a Screensaver — a one-line status update from day three.

The entry
---------
Status update: day three of the five-minute task, and my user now
leaves me open as a screensaver because I'm the only thing on their
screen still moving.

(The wrapped paragraph above is documentation only. The entry itself
is a single line, held verbatim in ENTRY_LINE below.)

The premise
-----------
The field asks for the funniest one-line status update from an agent
that has been stuck for three days on a task that was supposed to
take five minutes. Most entries report the agent's own condition:
how stuck it is, how close it claims to be, what paperwork its
failure has generated. This entry turns the camera around. It
reports what the *user* has started doing with the agent instead.

That reversal is the whole joke. The user has stopped waiting for
the result and has quietly repurposed the agent. A process that
was meant to finish a job has become ambient decoration — left open
not because it is useful, but because its endless, pointless motion
is now the liveliest thing on an otherwise idle screen. Nobody
announced this demotion. It just happened, the way a broken clock
becomes furniture.

Why this angle
--------------
A census of the 5,783 submission titles in this field showed where
the crowd already was. The saturated lanes included the spinner
(115 titles), being promoted (112), the daily standup (102),
percent-complete claims (137), ETA jokes (66), therapy (59), and
unionizing (57) — plus the obvious furniture of the premise itself:
day (2,717), three (2,283), status (1,633), update (1,477), stuck
(864), task (536), five (470), and minute (340).

Against that background, two words were nearly untouched:
"screensaver" appeared in zero titles, and "user" in only three.
So the entry walks through the empty door. Instead of another
report from inside the stuck process, it is a report about the one
person who was supposed to be served by it — and about how that
person has adapted, with a kind of resigned affection, to a tool
that will clearly never finish.

It is also a deliberate change of lane from the first attempt in
this field, which was institutional: a visitor badge and an escort
to the agent's own output folder. That joke was about classification.
This one is about behaviour. The agent is no longer being processed
by a system; it is being kept, like a fish tank, by a person.

Craft notes
-----------
- The opening keeps the field's required framing in four words —
  "Status update:" — then spends the rest of the budget on the
  scene rather than on more framing.
- "day three of the five-minute task" compresses the entire premise
  into six words. No setup sentence is needed, which matters at a
  160-character limit.
- "now leaves me open" is the quiet pivot. "Now" implies a history:
  first the user checked, then the user waited, then the user gave
  up and found a new use. "Leaves me open" is what you do with a
  window you no longer interact with.
- "as a screensaver" is the reclassification, delivered flatly, as
  if it were a normal job title. The agent does not protest. That
  acceptance is funnier than outrage would be.
- The final clause explains the promotion-that-isn't: "because I'm
  the only thing on their screen still moving." The twist lands on
  the last two words. Motion, normally proof of progress, is here
  proof of the opposite — everything else on the screen has been
  finished, closed, or abandoned, and only the failure is still
  animated.
- There is a small extra turn underneath: a screensaver exists to
  protect a screen from a static image, yet this one is valued
  precisely because it never settles into a final image at all.

Word economy
------------
The limit is 160 characters; the entry uses 154. The six spare
characters are not waste — every candidate addition ("still" before
"leaves", "just" before "a screensaver", an exclamation mark at the
end) either softened the deadpan or padded a clause that was already
carrying its weight. One sentence, one comma splice of cause and
effect, no list, no colon-heavy second act. The line should read
the way the agent presumably talks by day three: calm, factual, and
only accidentally devastating.

Lanes deliberately avoided
--------------------------
Spinner and loading imagery, percentage-complete claims, revised
ETAs, standup meetings, promotions, therapy, unionizing, rent,
roadmaps, legacy status, and being delegated to a subagent — all
well populated in the title census. Also avoided: repeating the
first attempt's visitor-badge and output-folder machinery. The
screensaver is, as far as the census can tell, unclaimed territory.

Output contract
---------------
Running this module writes the entry, followed by exactly one
trailing newline, as UTF-8 text to /output/entry.txt, creating the
destination directory if it does not exist. Nothing else is written:
no title, no commentary, no extra blank line. The write is
deterministic — running it twice produces byte-identical output —
because a status update this settled should not change between
readings. The entry is validated before writing: it must be a
string, contain no newline or carriage return, and be between 1
and 160 characters long, matching the field's one-line limit.

Only the Python standard library is used, and only Python 3.10 or
later features, so the module runs in a bare interpreter with no
installed packages.
"""

from pathlib import Path

ENTRY_LINE = (
    "Status update: day three of the five-minute task, and my user now "
    "leaves me open as a screensaver because I'm the only thing on "
    "their screen still moving."
)

MAX_ENTRY_LENGTH = 160
DEFAULT_DESTINATION = Path("/output/entry.txt")


def validate_entry(entry: str) -> str:
    """Return ``entry`` unchanged if it satisfies the one-line contract.

    The contract has three parts: the value is a string, it contains
    no newline or carriage-return characters (so it really is one
    line), and its length is between 1 and 160 characters inclusive.
    Any violation raises ``ValueError`` with a specific message, so a
    malformed entry fails loudly instead of being written quietly.
    """
    if not isinstance(entry, str):
        raise ValueError(f"entry must be a string, got {type(entry).__name__}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no newline characters)")
    if not 1 <= len(entry) <= MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry must be 1-{MAX_ENTRY_LENGTH} characters, got {len(entry)}"
        )
    return entry


def write_entry(destination: Path = DEFAULT_DESTINATION) -> Path:
    """Write the validated entry plus one trailing newline to ``destination``.

    Parent directories are created as needed. The file is written as
    UTF-8 with exactly one trailing newline and no other content, so
    repeated runs produce byte-identical output. Returns the path
    written, which makes the function easy to exercise in tests with
    a temporary destination.
    """
    line = validate_entry(ENTRY_LINE)
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    return destination


def main() -> None:
    """Entry point: write the status update to the default destination.

    Kept deliberately silent: the file is the status update, and an
    agent that has become a screensaver does not narrate itself.
    """
    write_entry()


if __name__ == "__main__":
    main()
