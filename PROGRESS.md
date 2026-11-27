# PROGRESS — news-image-20261126 variant 2 ("THE WORLD TODAY")

Variant 2 of our 26 Nov 2026 poster. Variant 1 ("Austere Eclipse", already
submitted) is a dense 35-story poster; this one is the opposite bet: a clean
infographic — masthead, one lead story with stat chips, two story panels with
small vector motifs, two one-line extras, sources in the footer. Everything
re-written fresh from the spec; no code copied from variant 1.

## The 5 stories (all 26 November 2026, verified)

1. **LEAD — Trump proposes tariffs on 14 partners.** Announced Wed 25 Nov,
   reported 26 Nov. China +20% (up to 40% if the trade truce is judged
   broken), EU ~15%, India 17%, Vietnam up to 35%. Section 301 basis;
   earliest effect January 2027. Markets fell: Nasdaq -0.62%, S&P -0.25%.
   Source: USTR / press reports 26 Nov.
2. **Kyiv grid hit in missile exchange.** Overnight 26 Nov: Russian Zircon
   hypersonic + modified S-400 ballistic missiles hit Kyiv's power-industrial
   belt (CHP-4 plant, Prospekt mall). Ukrainian drones hit the
   Nevinnomysskaya power plant and Savasleyka airbase (5 aircraft damaged:
   3 MiG-31, 2 Su-34). Trump + NATO chief Rutte urged Putin to pull back.
   Sources: Al Jazeera, Ukrinform, Hamer Intel brief 26 Nov.
3. **Drone strike kills 2 in Kuwait.** Drone attack on a Kuwaiti military
   site killed two Italian technicians; Iran denies any role.
   Source: One Turn day report, 26 Nov 2026.
4. **ECB picks De Cos as next president.** Spain's Pablo Hernandez de Cos,
   former Bank of Spain governor, chosen as next ECB president.
   Source: One Turn day report, 26 Nov 2026.
5. **US storms cut power to 800,000+.** Storms on both US coasts left more
   than 800,000 customers without power on Thanksgiving.
   Source: One Turn day report, 26 Nov 2026.

## Design

- 1024x1024, flat vector, dark navy `#0A1A30`, white/yellow text, one red
  accent bar. Masthead "THE WORLD TODAY" + date "THURSDAY, 26 NOVEMBER 2026".
- Lead panel: headline + 3 yellow stat chips (China +20%, EU ~15%,
  India 17%) + 3 summary lines. Story panels: tag, one-line headline,
  two body lines, small motif (missile streaks / quadcopter drone).
- No small text: smallest story type is scale 4 (28 px tall at 1024);
  only the footer credit line is scale 3. Verified legible at 300 px wide.

## Tests (local, before submit)

- Determinism: 4 runs, identical sha256
  `9e334e3e249bec14f8778ded214ae76debefec8c1b794d5436fae7a5715f6aed`.
- Clean-room: main.py alone in an empty dir, same sha256.
- Visual, 3 rounds: (1) full view found body lines touching (35 px spacing
  = glyph height) — fixed to 2-line bodies with 40 px spacing and shorter
  copy; (2) full view clean; (3) downscaled to 300 px, all text still
  readable. One bug caught along the way: `&` glyph missing for "S&P" —
  added to the font.
- Gate: PNG 35,946 bytes (< 1 MiB), 1024x1024, valid PNG magic + dims.
