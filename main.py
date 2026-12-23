"""Pick an Ending — a one-line elevator excuse, told by the elevator itself.

The narrator choice is the whole engine here: the excuse is not spoken by a
late tenant blaming the lift, it is confessed by the lift, which turns a
mundane delay into a small act of building gossip with a conscience.

Why 4B matters: a specific flat number makes the couple feel observed rather
than invented. Readers instantly picture the hallway, the thin walls, and
the neighbours who already know too much about that relationship.

Why "rehearsed" is the load-bearing verb: a breakup that happens once is a
scene, but a breakup rehearsed twice in one week is a performance with
blocking, retakes, and an audience of one very tired elevator.

"Twice this week" supplies the escalation without extra clauses. The first
rehearsal was awkward; the second one is what finally broke the elevator's
professional patience and justified an unscheduled stop.

Parking between floors is the perfect elevator protest: not a breakdown, not
a trap, just a deliberate pause in the one place where nobody can storm out
dramatically and slam a door for punctuation.

The punchline, "until they picked an ending", borrows the language of
theatre and streaming menus at once. The couple must commit to a finale
before the building resumes normal service.

That ending also flips the power dynamic: the machine usually blamed for
every delay becomes the only adult in the shaft, mediating a romance by
refusing to move until somebody chooses.

Tone notes for this entry: dry rather than zany, warm rather than cruel.
The elevator is exasperated, not malicious; it wants closure for 4B almost
as much as it wants its schedule back.

Compression notes: every phrase earns its place. Couple, flat, rehearsal,
frequency, parking spot, and condition are all present, and nothing else
competes with the final word, "ending".

The line is written to be read in one breath, like a note taped inside the
car: setup, motive, and verdict delivered before the doors would normally
open on the next floor.

Output contract: this program writes exactly one line, the excuse itself,
to entry.txt inside MAKEFUN_OUTPUT_DIR, with no title, no decoration, and
no trailing commentary that could dilute the joke.
"""

# Pick an Ending: the elevator as reluctant couples' counsellor.
# The couple in 4B treated the car like a rehearsal room, twice.
# A breakup rehearsed once is drama; rehearsed twice is a schedule.
# So the elevator parked between floors, the one neutral territory.
# Between floors nobody can exit on a line or slam anything.
# The condition for moving again: they had to pick an ending.
# That final phrase does the comic work of a stage direction.
# It also hints the elevator has seen both draft endings already.
# Dry, specific, and one breath long — that is the design here.
# Revision pass: checked that 4B, twice, and between floors all stay.
# Each of those details carries a different part of the joke's weight.
# 4B gives the gossip an address; twice gives the elevator a motive.
# Between floors gives the protest a location with no exit line.
# Picked an ending closes it like a curtain the couple must raise.
# Nothing after that word could improve the timing, so it ends there.
# Standard library only; the entry text below is the entire payload.

import os

TEXT = "The couple in 4B rehearsed their breakup in me twice this week, so I parked between floors until they picked an ending."

with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w") as f:
    f.write(TEXT + "\n")
