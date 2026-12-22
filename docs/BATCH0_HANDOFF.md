# Paws & Keys Batch 0 — handoff to Claude Code (QA + merge)

Prepared Dec 22, 2026 by Muse (Zuck). DO NOT merge to main without Nikhil QA.
Branch: `batch0-painted-layers` (this doc + jobs file only; binary layers are
in Muse workspace `~/workspace/paws-batch0/` — contact-sheet.jpg, layers/*.png
transparent cutouts, raw/*.png — because the GitHub connector snapshot push is
UTF-8 only. Regenerate or transfer binaries before integrating.)

## What was done
- OpenRouter connected via Secure Vault (`custom.openrouter`), key verified
  with harmless GET /api/v1/auth/key.
- Generated 6 proof layers with google/gemini-2.5-flash-image, total $0.2326:
  kid-base, hair, outfit (teal hoodie), hat (wizard), pet (orange cat),
  pet-accessory (red bow tie). Prompts in jobs.json on this branch
  (tools/art/batch0_jobs.json).
- White-background cutout to transparent PNG, manual anchor placement QA,
  contact sheet with combos + tint checks.

## QA findings (honest)
- Style: matches approved proof sheet, impressive, consistent navy outline.
- Alignment: works with per-layer anchor/scale (hair on head, hat on hair,
  bow on pet). Naive full-frame overlay does NOT work — production must use
  reference-render bbox fit (pk_ref.js -> repaint -> pk_cut.py) as scoped.
- Outfit hood covers mouth slightly at proof scale; lower outfit anchor or
  regenerate hoodie with lower collar.
- Tint: skin multiply ramp works dark/light. Outfit multiply goes muddy
  (teal base) — generate outfits neutral grey for tint, or hue-rotate.
  Pet multiply weak — neutral pet base needed for recolors. Hair tint ok.
- Eyes/mouth: keep SVG alive layer on painted head as scoped.

## Next steps for Claude
1. QA contact sheet with Nikhil; get style/alignment sign-off.
2. Transfer/regenerate 6 layers into assets/avatar + assets/pets (WebP),
   wire AVATAR_ART/PET_ART with SVG fallback like CRITTER_ART.
3. Production batches per scope: kid core ~37, hats/extras ~43, gear ~18,
   pets ~40, last critters 21; ~165 images, ~$9 OpenRouter, cap $15.
   Use reference renders for alignment, neutral bases for tint layers.
4. Update docs/VISUAL_ASSETS.md, test dress-up combos, then merge.
