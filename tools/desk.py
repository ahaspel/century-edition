"""The proofreading desk for the Century: the engine's (wikikit.scan.desk_site,
which says how it works and what its commands do), with what is the book's own.

    uv run python tools/desk.py site OUT PERSON BRANCH [--each N] [--send-id ID]
    uv run python tools/desk.py index OUT
    uv run python tools/desk.py apply SRC [VOL:PAGE[-PAGE] ...]
    uv run python tools/desk.py give PERSON VOL:PAGE[-PAGE] ...
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from century import TEXT_STARTS
from century.flags import page_flags
from century.rules import SENSE_NUMBER
from century.scans import scan
from wikikit.scan import supplied
from wikikit.scan.desk_site import DeskBook, main

_HEAD = re.compile(r"^\{\{RunningHeader\|([^|{}]*)\|([^|{}]*)\|([^|{}]*)\}\}$")


def _head(volume: int, page: int):
    if not supplied.path_for(volume, page).exists():
        return None
    m = _HEAD.match(supplied.page_parts(supplied.read(volume, page)["raw_text"])[0].strip())
    return m if m and m.group(2).strip().isdigit() else None


def label(volume: int, page: int) -> str:
    """The page as the book numbers it, from its running head (the printed
    number and guide words) — or, on a page printed without one (the first
    of a letter), from the next page's."""
    m = _head(volume, page)
    if m:
        return f"Vol. {volume}, p. {m.group(2).strip()} ({m.group(1).strip()} – {m.group(3).strip()})"
    after = _head(volume, page + 1)
    return f"Vol. {volume}, p. {int(after.group(2)) - 1}" if after else f"Vol. {volume}, leaf {page}"


HELP = """\
      <p><b>Flags.</b> Words in yellow were caught by checks on the book's own order and notation, such as a headword
      out of alphabetical order or a mark not in the pronunciation key. Click a flag to find it in the wikitext.
      A flag is a pointer, not a verdict: the page may well print what was read.</p>
"""

CENTURY_DESK = DeskBook(
    name="Century", repo="ahaspel/century-edition", label=label, scan=scan,
    css=Path(__file__).with_name("desk.css"), starts=TEXT_STARTS, flags=page_flags,
    sense_number=SENSE_NUMBER, help=HELP, several_volumes=True)

if __name__ == "__main__":
    sys.exit(main(CENTURY_DESK, sys.argv[1:], __doc__))
