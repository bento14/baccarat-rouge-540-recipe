"""Baccarat Rouge 540 at Home v2 (make.fun entry).

One short DIY recipe to /output/entry.txt, rebuilt from the public notes:
saffron and jasmine on top, amberwood and ambergris in the heart, fir
balsam, cedar, sugar cane, ambroxan and oakmoss in the base. All materials
are 10% dilutions so the drops read as true proportions: 100 drops = 5.0 ml
concentrate, diluted with 25 ml perfumer's alcohol to 30 ml (~17% EDP).
"""

from pathlib import Path

ENTRY = """BACCARAT ROUGE 540 AT HOME — 30ml EDP (~17%), inspired-by from public notes only. All 10% dilutions; 20 drops≈1ml.
TOP saffron 12 drops, jasmine sambac 10. HEART ambroxan 28 (ambergris molecule), amberwood accord (Iso E Super type) 18. BASE cedarwood 8, fir balsam 8, cane-sugar tincture 14, oakmoss 2. Total 100 drops=5ml. Saffron>jasmine: metallic sparkle; ambroxan+amberwood: radiance; fir/cedar/oakmoss stop sugar turning syrupy.
Source absolutes/ambroxan/amberwood/fir balsam from a perfumery shop. Tincture: heat 1g cane sugar to amber, dissolve in 10ml alcohol, filter.
Mix base, heart, top in amber glass; add 25ml 190-proof perfumer's alcohol (5+25=30ml). Macerate 4 weeks, 15-20°C dark, shake weekly; chill 24h, coffee-filter, rest 3 days. Settled: blotter alcohol fades in 10min, sugar/amber merged; saffron biting = wait a week.
Wear 1 spray, max 2, pulse points; don't rub. Patch-test 24h; no broken skin/neat oakmoss. Flammable, ventilate. Store cool/dark, away from heat/children."""

assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
print(f"wrote {len(ENTRY)} characters to {out}")
