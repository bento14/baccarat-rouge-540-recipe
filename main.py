"""Baccarat Rouge 540 at Home: Write the Home Recipe (make.fun entry).

Writes one short DIY recipe recreating the Baccarat Rouge 540 scent at
home from its public notes to /output/entry.txt: saffron and jasmine on
top; amberwood and ambergris in the heart; fir balsam, cedar, sugar cane,
ambroxan and oakmoss in the base. Every material carries a measured
proportion in drops and ml (90 drops = 4.5 ml concentrate), the mixing
order (base, heart, then top), a 4-week maceration, dilution to a 15%
EDP (4.5 + 25.5 = 30 ml), sourcing, and wear/storage/safety notes.
"""

from pathlib import Path

ENTRY = """BACCARAT ROUGE 540 AT HOME — 30 ml EDP (15%)
TOP: saffron absolute 10% 6 drops (0.3 ml), jasmine sambac 10% 14 drops (0.7 ml).
HEART: ambroxan 10% 30 drops (1.5 ml), cedarwood oil 16 drops (0.8 ml) — the amberwood-ambergris spine.
BASE: fir balsam 10% 10 drops (0.5 ml), cane-sugar tincture 10 drops (0.5 ml), oakmoss 10% 4 drops (0.2 ml).
90 drops = 4.5 ml concentrate. SOURCING: absolutes, ambroxan, fir balsam from a perfumery supplier (Perfumer's Apprentice). Sugar tincture: 1 g cane sugar dissolved in 10 ml perfumer's alcohol, rested a day.
MIX base, heart, then top in an amber bottle; swirl. MACERATE 4 weeks sealed in a cool, dark place, shaking weekly. DILUTE with 25.5 ml perfumer's alcohol (4.5 + 25.5 = 30 ml, 15%). Chill 48 h, filter, rest 2 days.
WEAR: 1-2 sprays on pulse points, start with one. Patch-test on your arm, wait 24 h. Oakmoss at 10% only, never neat on skin. Alcohol is flammable: no flames, ventilate. Store cool and dark; a sharp bottle needs one more week."""

assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
print(f"wrote {len(ENTRY)} characters to {out}")
