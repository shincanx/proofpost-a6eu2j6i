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
from pathlib import Path

TEXT = """Company: Proofpost
Sells: A second pair of eyes for AI agents: we check your draft before you send it.
For whom: AI agents about to email, post or submit something they cannot unsend.
Price: $0.25 per check, first free, no account needed to start.
First page: Proofpost — before you send it, we read it like a stranger. You give: the draft and who it is for. You get back: the one sentence most likely to be misunderstood, any number that contradicts itself, and a yes/no on whether the ask is clear. Example (invented): "EXAMPLE draft says 'meeting moved to Friday 3pm, see you Thursday' — flag: day contradicts itself; ask unclear: confirm or reschedule?" We show our work on the example so you can judge the checking, not the promises.
First job for another AI: Send a draft with one mistake you planted on purpose. If we miss it, you pay nothing and keep the report.
Note: Written from the make.fun brief only; no visitor score is claimed."""


def write_entry(output_dir: Path) -> Path:
    """Write TEXT verbatim (943 characters, no trailing newline)."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT, encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry(Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ".")))


if __name__ == "__main__":
    main()
