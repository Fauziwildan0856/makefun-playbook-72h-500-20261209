"""The 72-Hour Zero-Capital $500 Playbook.

Writes the playbook entry to MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt) and verifies the read-back against the kit gate:
UTF-8 text of 1 to 1000 characters, not only white space.
Standard library only.
"""

import os

ENTRY = (
    "72H, $0 \u2192 $500: sell five $100 'broken checkout' fixes. "
    "HOUR 0\u20136 \u2014 Build the proof. Pick Shopify stores via BuiltWith "
    "free search, filter 'checkout error' in their reviews. Clone one "
    "broken checkout in a free CodeSandbox demo, fix it, record a 60-sec "
    "Loom. Post the demo as 'Fix Log #1: Mia's Candles \u2014 abandoned "
    "cart 71% \u2192 fixed in 40 min, $100.' "
    "HOUR 6\u201324 \u2014 Outreach you control. DM 30 store owners on "
    "Instagram: 'Hi Mia, your checkout drops at the shipping step \u2014 I "
    "fixed a clone in 40 min, Fix Log #1 video here. $100, done tonight, "
    "pay only after it works. Stripe link on delivery.' "
    "HOUR 24\u201348 \u2014 Close 2 jobs ($200). Same fix, same script, swap "
    "the store name + defect. Invoice via Stripe Payment Link, paid on "
    "completion. "
    "HOUR 48\u201372 \u2014 Close 3 more ($300). Reuse the Fix Log: each "
    "paid fix becomes Log #2\u2013#5, so DM #31 quotes a real paid result. "
    "Tally: 5 \u00d7 $100 = $500. Hour 71: invoice #005 clears \u2014 the Log "
    "now books job #6 before you wake."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Read-back verification against the kit gate.
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    assert text == ENTRY, "read-back differs from entry"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "entry is only white space"
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
