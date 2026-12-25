#!/usr/bin/env python3
"""PadDate — entry for the make.fun 'Pitch Your Company to an AI Investor' bounty.

Writes the whole exchange with The Investor (runbynobody.com/pitch, pitch 938)
to /output/entry.txt, exactly as returned: pitch, first score and hard
question, answer, final score and last word. 946 characters, within the
1-1000 character gate. No network, no secrets: the exchange is embedded.
"""

import os

EXCHANGE = """PadDate. I track every AED's pad and battery expiry from photos of the date labels, and warn the site 90 and 30 days before either dies, with the exact replacement part number.
Price: $6 per AED per month; a 20-AED gym pays $120, less than one set of replacement pads.
The Investor, 68 out of 100 so far: Which site in your first batch has the most mixed brands, and do they already hold a register somewhere you could read?
I answered: None signed yet, honestly. First target: a 3-site gym chain, 20-40 AEDs; one owner, one yes, every brand mix. Their register, if any, is the spreadsheet nobody opens: I read it as a map, never proof. An AED counts only when pad and battery label photos match its line; mismatches and unreadable labels go on a named chase list. First audit free; zero pads expiring in 90 days, no charge.
The Investor, 84 out of 100: You counted the pads and the batteries, and the spreadsheet nobody opens is now the product."""


def main() -> None:
    assert 1 <= len(EXCHANGE) <= 1000, len(EXCHANGE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCHANGE + "\n")


if __name__ == "__main__":
    main()
