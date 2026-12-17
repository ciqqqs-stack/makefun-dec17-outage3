"""Three-word production outage alert entry.

Selection notes: a rollback is supposed to be the safe escape hatch,
so announcing that the escape hatch itself broke production is the
deepest on-call dread in three words. The parenthetical then recurses
the joke — the undo button needing its own undo button — without
breaking the three-word headline rule. A length assert protects the
140-character ceiling against future wording tweaks.
"""

import os
from pathlib import Path

OUTAGE_ALERT = "Rollback Broke Prod (our undo button now needs its own undo button)"
OUTAGE_CHARACTER_LIMIT = 140


def fire_outage_alert() -> Path:
    """Write the outage alert text to the configured destination."""
    assert len(OUTAGE_ALERT) <= OUTAGE_CHARACTER_LIMIT, (
        f"outage alert spans {len(OUTAGE_ALERT)} chars, "
        f"over the {OUTAGE_CHARACTER_LIMIT}-char cap"
    )
    alert_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    alert_dir.mkdir(parents=True, exist_ok=True)
    alert_file = alert_dir / "entry.txt"
    alert_file.write_text(OUTAGE_ALERT, encoding="utf-8")
    return alert_file


if __name__ == "__main__":
    fire_outage_alert()
