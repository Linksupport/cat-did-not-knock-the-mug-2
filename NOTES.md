# NOTES

## Round 1 — Composition plan

Goal: one 1024x1024 PNG, cat on RIGHT, red mug toppled on LEFT, joke readable at thumbnail size.

Layout (1024 coords):
- Background: wall soft mint/cream #eef3e4 from y=0 to y=680; table warm wood #a9743f y=680..1024, lighter front-edge strip near bottom.
- Window top-left: pale blue #cfe8f5 rect x80..380 y90..430, white frame + cross bars, simple sun circle.
- Hanging plant top-right (green arcs on a small pot).
- Cat (right): body ellipse cx700 cy750 rx200 ry235 grey #8d9299 with darker tabby stripe arcs; cream belly ellipse cx700 cy830 rx110 ry140; head circle cx700 cy460 r165; ears polygons (pink inner); eyes white r44 at cx638/762 cy450, green iris r25, pupil r12, highlight dot; raised eyebrow arcs; nose pink cy520; tiny "o" mouth; whiskers; blush; front paws cream ellipses at bottom; ONE raised paw beside head (cream ellipse + pink pads); tail grey thick arc curled on table left of body.
- Mug toppled LEFT: horizontal rounded-rect body x150..420 y600..725 red #c8402e; mouth ellipse cx150 cy662 rx36 ry62 dark coffee #3d2113 with red rim ring (mouth faces LEFT); handle thick red arc above body x220..380.
- Coffee spill: 5-7 same-color #5a3421 ellipses on table x90..520 y740..850 + one lighter highlight ellipse; no rings/outlines.
- Paw prints: 3 small dark-brown paw shapes (pad + 3 toes) trailing from spill toward cat.
- Soft ellipse shadows under cat and mug.

Architecture: hand-written PNG encoder (zlib + struct), render directly into bytearray(1024*1024*3), pixel (x,y) index = (y*1024+x)*3. Shapes: filled rect, filled ellipse, filled polygon, thick line (distance to segment), ring/arc. No text/watermark/brands.

Self-check pixels to verify: (10,10) wall, (700,460) between-eyes grey, (512,1000) table, (150,662) dark coffee.

## Round 2 — Critique

- Correct side/positions: cat right, mug left, spill under mug, paw prints trailing right toward cat — matches brief.
- The raised paw at (470,470) overlaps the head (head spans 535..865); paw sits mostly outside head on the left, reads as "politely raised" beside the head. OK but toe dots tiny; fine at thumb.
- Concern: mug body rect (150..420) plus caps at cx285 → extends past the brief's x150..420 for the handle arc only (handle is separate). Body itself within range. Mouth ellipse at cx150 is at the left edge — brief says mouth faces LEFT, correct.
- Spill uses 8 ellipses (slightly above the 5-7 cap). Reduce to 7 same-color + 1 highlight to obey "5-7 SAME-color ellipses + one highlight".
- "between-eyes" check at (700,460) may land on nothing (gap between eyes is head grey, but 460 is above the eye row; eyes at cy450 span ~406..496, x700 is between 638 and 762 eyes → grey). Good.
- Forehead stripes loop divides by dy/120 only via arc_seg, harmless.
- Redundant `ring`/`arc` helpers left in; keep only what's used for compactness (under 14KB target is fine).

## Round 3 — Fixes + final verification

- Reduced spill from 8 to 7 same-color ellipses + 1 highlight to obey the 5-7 cap.
- Paw prints kept small but relocated just off the body edge; tail kept; forehead stripes kept.
- Verification: PNG written to /output/entry.png, dimensions 1024x1024; self-check pixels: (10,10) wall #eef3e4, (700,460) between-eyes grey, (512,1000) table wood, (150,662) dark coffee.

## Round 4 — Critique (reviewer saw the render)

1. Raised paw floats detached to the left of the head with no arm connecting it to the shoulder — reads as a dismembered paw, not an innocent "paw up".
2. Forehead stripes read as angry eyebrows: the two slanted brow lines above the eyes look like a scowl, contradicting the innocent expression.
3. Mug handle is a red ring at the left mouth end; it should be a thick arc ABOVE the body (x220-380), with the mouth ellipse staying at the left end.
4. Hanging plant top-right floats like a hat; remove it and add a small wall clock circle instead.
5. Paw prints are tiny and sit on the cat's body; make 3 bigger prints on the table trailing from the spill's right edge toward the cat's feet.
6. Body reads as a plain grey egg; add a cream chest patch connecting the belly up to the chin.

## Round 5 — Fixes + final verification

Applied each fix exactly, no redesign:
1. Raised paw now has a grey arm (thick_line from shoulder (545,645) to (475,495)) connecting it to the body, cream paw ellipse + pink pad/toes at the end beside the head.
2. Removed the two slanted brow lines; added 3 short vertical tabby stripes on top of head (thin, lighter #9a9ea4) at x660/700/740. Expression is wide-eyed innocent.
3. Mug handle moved to a thick red arc ABOVE the body (arc_seg around cx300 cy615 r85), mouth ellipse stays at left end (cx150) with a red rim ring there.
4. Removed hanging plant; added a small wall clock circle (brown ring + white face + two hands) at top-right.
5. Paw prints made bigger (s = 2.0/2.3/2.5) and placed on the table at (540,850)/(600,895)/(660,940), trailing from the spill toward the cat's feet.
6. Added cream chest patch (ellipse cx700 cy660 rx82 ry96) connecting the belly up to the chin.

Verification:
- Dimensions: 1024x1024.
- Size: 15904 bytes (under 1 MiB).
- Self-check pixels: (10,10) wall = (238,243,228) #eef3e4; (700,460) between-eyes = (141,146,153) #8d9299 grey; (512,1000) table = (169,116,63) #a9743f; (150,662) coffee = (61,33,19) #3d2113. All match expected.

