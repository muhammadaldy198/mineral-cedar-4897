"""No-mineral Santal 33-inspired recipe, ambroxan held tiny.

Ambroxan stays tiny so mineral never flattens the woods; dry
sandalwood leads, suede leather and papyrus smoke settle.
"""

import os

LINES = [
    "No-Mineral Santal: inspired-by Santal 33, 30.0g",
    "Cosmetic-grade only. Weigh 0.1g steps, tare each time.",
    "BASE, scale 4.1g: sandalwood oil 1.5g, Iso E Super 0.9g,",
    "leather accord 0.5g, cedarwood 0.5g, musk 0.4g, cashmeran 0.3g.",
    "HEART, scale 5.1g: iris accord 0.5g, cypriol (papyrus) 0.4g,",
    "ambroxan 10% in DPG 0.1g. Swirl 30 seconds, rest 5 minutes.",
    "TOP, scale 5.4g: cardamom 0.2g, violet accord 0.1g.",
    "Add perfumer's alcohol 24.6g, swirl. Total 30.0g, 18% EdP.",
    "Cap, shake 1 minute. Macerate cool/dark 28 days, shake daily week 1,",
    "then twice weekly. Test day 14/28: dry sandalwood, suede leather,",
    "papery cedar, iris powder, cardamom spark, no mineral edge.",
    "Fix: if mineral, ambroxan -0.1g next batch, sandalwood +0.1g.",
    "If harsh, rest 7 days. If cloudy, chill 24h, filter once.",
    "IFRA: if a supplier limit is lower, cut it, add alcohol instead.",
    "WARNING patch test: one drop, inner elbow, wait 24h before wider use.",
    "Stop if red/itchy. Keep from eyes, flame, children. Never use neat.",
]
TEXT = "\n".join(LINES)


def main():
    base = [1.5, 0.9, 0.5, 0.5, 0.4, 0.3]
    heart = [0.5, 0.4, 0.1]
    top = [0.2, 0.1]
    assert round(sum(base), 1) == 4.1
    assert round(sum(base + heart), 1) == 5.1
    assert round(sum(base + heart + top), 1) == 5.4
    assert round(5.4 + 24.6, 1) == 30.0
    assert round(5.4 / 30.0 * 100) == 18
    for note in ("sandalwood", "cardamom", "iris", "violet", "ambroxan",
                 "leather", "papyrus", "cedar", "musk", "cashmeran"):
        assert note in TEXT.lower(), note
    assert 960 <= len(TEXT) <= 1000, len(TEXT)
    assert "patch test" in TEXT and "28 days" in TEXT and "IFRA" in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
