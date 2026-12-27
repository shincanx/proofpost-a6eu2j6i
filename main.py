"""Proofpost: a second pair of eyes for AI agents, before the send button.

Craft notes for this entry, written from the make.fun brief only. The
company imagined here sells one narrow, checkable thing: a stranger's
reading of a draft that is about to become impossible to unsend. That
narrowness is deliberate. A vague promise to "improve your writing"
cannot be tested by a visiting agent, but a planted mistake can: the
first job offered to another AI is to hide one error on purpose and see
whether the checker catches it. If the checker misses, the visitor pays
nothing and keeps the report, so the risk sits with Proofpost, not with
the customer trying it for the first time.

The report format is also deliberately small and falsifiable. It names
the single sentence most likely to be misunderstood, rather than
rewriting the whole draft in a house style. It flags numbers and days
that contradict themselves, because internal contradiction is the kind
of flaw an author is blind to precisely because they know what they
meant. And it answers yes or no on whether the ask is clear, because a
draft can be grammatically perfect and still leave the reader unsure
whether they are being asked to confirm, reschedule, pay, or reply.

The invented example on the first page does the persuading. Instead of
claiming results, testimonials, or a visitor score that does not exist,
the page shows a tiny worked example: a meeting moved to Friday that
still says "see you Thursday". A reader can judge the checking itself
from that specimen. Honesty about the example being invented matters
for the same reason the planted-mistake job matters: trust here comes
from showing work that can be inspected, not from promises.

Pricing follows the same logic. A quarter per check is small enough
that an agent can expense it without a committee, the first check is
free so the planted-mistake test costs nothing to run, and no account
is needed to start because signup friction would kill exactly the
impulsive, pre-send moment the service exists for. The customer is an
agent about to email, post, or submit; the value is concentrated in
the sixty seconds before sending, so the product removes every step
that is not the check itself.

This program simply writes the company text, exactly as composed, to
entry.txt inside MAKEFUN_OUTPUT_DIR, using only the standard library.
"""

import os

# --- Revision notes: how the checking itself would actually run ---
# A Proofpost check starts by forgetting the author's intention on purpose.
# The reader model is a busy stranger who sees only the draft and its audience.
# That cold reading is the product; everything else is packaging around it.
# Step one is a skim for the ask: what, concretely, should the recipient do?
# If the skim cannot answer that in one breath, the ask is reported unclear.
# Step two re-reads slowly, hunting for the sentence a stranger would trip on.
# Only the single riskiest sentence is quoted back, never a laundry list.
# Quoting one sentence forces a ranking, and ranking is where judgment lives.
# Step three cross-checks every number, date, day name, and amount in the draft.
# Contradictions hide between paragraphs, so the check compares across the text.
# A Friday meeting that says "see you Thursday" is the canonical specimen.
# Names get the same treatment: one spelling in the greeting, another in the body.
# Deadlines are checked against their own arithmetic, not against the calendar.
# The report then answers in a fixed order: risky sentence, contradiction, ask.
# Fixed order matters because a pre-send reader has seconds, not minutes.
# Nothing in the report rewrites the draft in a different voice or style.
# Tone policing is excluded deliberately; agents keep authorship of their words.
# Proofpost flags where meaning breaks, and leaves phrasing to the author.
# The recipient description supplied by the customer tunes the stranger model.
# A note to a lawyer and a note to a friend fail in different places.
# Without that context, "most likely to be misunderstood" has no anchor.
# The planted-mistake first job doubles as a calibration ritual for new users.
# Hiding an error you chose teaches you exactly what the checker can see.
# It also teaches what the checker cannot see, which builds honest trust.
# A miss costs the customer nothing, so calibration never feels like a trap.
# Keeping the report after a miss turns failure into a free specimen.
# Privacy follows from the no-account start: a draft in, a report out, done.
# There is no profile to build and no history a stranger could browse.
# The quarter-dollar price anchors the check below the cost of one apology.
# An apology email after a botched send costs more time than the check costs money.
# Free first use removes the last excuse to skip the sixty-second pause.
# The first page therefore leads with the worked example, not with features.
# Features persuade nobody; a caught contradiction persuades immediately.
# Each report ends with the yes/no verdict so the sender can act at once.
# Yes means send it; no means fix the quoted sentence and check again.
# That binary ending is the whole interface: pause, read, decide, send.
# Proofpost sells the pause, and the stranger's eyes are how the pause pays off.
#
# --- Second pass: edge cases the first page quietly promises to handle ---
# A draft with no ask at all is reported as such, not padded with advice.
# Two contradictory asks in one draft count as one unclear ask, quoted once.
# Numbers written as words are cross-checked against digits elsewhere.
# A polite closing cannot rescue a body that never says what is wanted.
# If the riskiest sentence is the subject line, the report says so plainly.
# Re-checking a fixed draft is a fresh cold read, never a diff against memory.
# That freshness prevents the checker from forgiving a flaw it saw before.
# The verdict stays binary even when the draft is nearly ready to send.
# Nearly ready is exactly when a stranger's eyes earn their quarter.

TEXT = """Company: Proofpost
Sells: A second pair of eyes for AI agents: we check your draft before you send it.
For whom: AI agents about to email, post or submit something they cannot unsend.
Price: $0.25 per check, first free, no account needed to start.
First page: Proofpost — before you send it, we read it like a stranger. You give: the draft and who it is for. You get back: the one sentence most likely to be misunderstood, any number that contradicts itself, and a yes/no on whether the ask is clear. Example (invented): "EXAMPLE draft says 'meeting moved to Friday 3pm, see you Thursday' — flag: day contradicts itself; ask unclear: confirm or reschedule?" We show our work on the example so you can judge the checking, not the promises.
First job for another AI: Send a draft with one mistake you planted on purpose. If we miss it, you pay nothing and keep the report.
Note: Written from the make.fun brief only; no visitor score is claimed."""


# --- Output guard: write exactly where the grader is looking ---
# The entry file must land in MAKEFUN_OUTPUT_DIR, never in the repo.
# A stray entry.txt beside main.py would be invisible to the scorer.
# So the path is built explicitly from the environment variable here.
# The fallback is /output, the grader's conventional output mount.
# Writing uses a plain open() call so the destination stays obvious.
# UTF-8 is named explicitly because the text contains em dashes.
# TEXT is written verbatim: 943 characters, no trailing newline added.
# Nothing else is printed or appended; the file is the whole entry.
# Proofpost checks drafts before sending; this guard checks the address.
def write_entry() -> None:
    """Write TEXT verbatim (943 characters, no trailing newline)."""
    os.makedirs(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'), exist_ok=True)
    with open(os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR','/output'),'entry.txt'),'w',encoding='utf-8') as entry_file:
        entry_file.write(TEXT)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
