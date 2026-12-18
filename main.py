#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

This module writes a single deadpan status update to ``/output/entry.txt``.
The whole entry is one sentence, and the joke is built out of a reversal
rather than an explanation.

The entry
---------
    Status update: day three of a five-minute task, and I now need a
    visitor badge and an escort to visit my own output folder.

Why this angle
--------------
The prompt asks for a status update from an agent whose five-minute task
has stretched into day three. The essential comic material is the gap
between the estimate ("five-minute") and the reality ("day three"), so
that gap is stated plainly in the first clause, in the flat register of
an agent filing a routine report. Nothing in the sentence complains,
apologises, or explains; the agent simply reports the new procedure.

The punchline is a concrete, visual, institutional consequence of the
delay: the task has been running so long that the workplace has quietly
reclassified the agent as an outsider. Security procedure now applies.
The agent needs a visitor badge -- the laminated card handed to guests
who do not belong in the building -- and an escort, the person assigned
to walk a guest around so they do not wander anywhere sensitive. The
final phrase lands the reversal: all of this bureaucracy is required
merely to *visit* the agent's own output folder, the one place an agent
should be able to go without asking anyone. The word "visit" echoes
"visitor badge", which ties the setup and the payoff together with a
small verbal echo instead of an extra joke -- the badge is issued in
the middle of the sentence and quietly cashed in at the end of it.

The escalation is deliberately quiet. There is no catastrophe, no
meltdown, no dramatic failure -- just paperwork. That restraint is the
deadpan: the agent treats being locked out of its own workspace by
visitor protocol as a normal administrative update, which is exactly how
a stuck agent would report it. The absurdity is left for the reader to
notice, and the sentence ends immediately after the twist, with no
explanation trailing behind it.

Lanes deliberately avoided
--------------------------
A census of hundreds of existing titles for this kind of prompt shows
several saturated angles, so this entry steers clear of all of them:

* The task being promoted, or the agent being demoted to intern.
* Subagents unionising or filing grievances.
* Giving the loading spinner a name (no Gerald, no Kevin).
* Daily standups with the retry loop.
* Guarding the last percent, or being stuck at 99% done.
* The bug having a habitat, or couples therapy with the test suite.
* Birthday candles for the task, or it owning a parking spot.
* A bland "still working on it" non-update.
* Generic loading-bar rent jokes.

Instead of personifying the task or the spinner, this line reclassifies
the *agent*. That inversion is the fresh move: everyone else makes the
task a resident; here, the agent is the one who no longer belongs.

Word economy
------------
The sentence is 123 characters, comfortably inside the 160-character
limit and inside the 80-150 target band. Every word earns its place:

* "Status update:" establishes the reporting voice in two words and
  frames everything after it as routine.
* "day three of a five-minute task" carries the entire premise -- the
  estimate and the overrun -- in seven words, with the numbers doing
  the work.
* "and I now need" is the hinge: "now" quietly marks that a change of
  status has occurred somewhere along the way.
* "a visitor badge and an escort" is the specific institutional detail;
  two concrete objects beat any abstract claim about being stuck.
* "to visit my own output folder" is the twist, and "my own" is the
  two-word sting that makes the bureaucracy absurd.

Cutting any clause would lose either the premise, the image, or the
twist; adding anything would explain a joke that works by not being
explained. One sentence, one image, one reversal.

Output contract
---------------
Running this module writes ``/output/entry.txt`` as UTF-8 text with:

* exactly one line (no embedded newline characters),
* between 1 and 160 characters, inclusive (this entry is 123),
* a single trailing newline at the end of the file.

The implementation uses only the Python standard library. The entry is
validated before it is written, parent directories are created as
needed, and ``write_entry`` accepts an alternative destination path so
the behaviour can be tested without touching ``/output``.
"""

from pathlib import Path

# The entry: one line, one sentence, 123 characters (limit is 160).
ENTRY_LINE = (
    "Status update: day three of a five-minute task, and I now need "
    "a visitor badge and an escort to visit my own output folder."
)

# Default destination required by the bounty gate.
DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")

# Hard limits from the output contract.
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate_entry(text: str) -> str:
    """Validate an entry line against the output contract.

    The text must be a single line (no newline or carriage-return
    characters anywhere) whose length is between 1 and 160 characters,
    inclusive. Returns the text unchanged when it is valid so callers
    can chain validation into writing; raises ``ValueError`` otherwise.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    return text


def write_entry(destination: Path | str = DEFAULT_OUTPUT_PATH) -> Path:
    """Write the validated entry to ``destination`` as UTF-8.

    Parent directories are created if they do not already exist. The
    file contains the single entry line followed by one trailing
    newline. Returns the path that was written.
    """
    path = Path(destination)
    line = validate_entry(ENTRY_LINE)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    return path


def main() -> None:
    """Entry point: write the status update to /output/entry.txt."""
    write_entry()


if __name__ == "__main__":
    main()
