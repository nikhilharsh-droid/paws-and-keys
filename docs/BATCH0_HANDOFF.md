# Paws & Keys Batch 0 v2 — proof-quality rebuild

Dec 22, 2026. DO NOT merge without Nikhil QA. Branch `batch0-painted-layers`.

## Why v2
v1 (gemini-2.5-flash-image, text-only) rejected by Nikhil: "that looks bad / needs to look like the proof."
v2 uses **google/gemini-3-pro-image** via OpenRouter with the approved proof sheet + base kid as reference images on every call. Cost $0.6973 for 5 layers (~$0.14/img). Full ~165 layers at this quality ≈ $23-29, not $9.

## Files (Muse workspace ~/workspace/paws-batch0-v2/)
- contact-sheet.jpg — base, hair, outfit, hat, wizard composite, pet, bow, pet+bow
- raw/*.png (2K), layers/*.png transparent cutouts, gen.py (reference-anchored prompts)
- Base = approved Muse-generated kid (proof panel 1 quality)

## QA
- Quality matches proof: glossy painted shading, outlines, saturation. Pet/bow excellent.
- Hair raw included ghost lower body — cropped top 48% for layer; production prompt must forbid body remnants / regenerate.
- Robe center panel is opaque dark — composite masks center strip; production outfit should be generated open/transparent-center or masked in pipeline.
- Hat brim underside perspective; composite anchor needs per-layer tuning (hat high, robe low).
- Alignment still needs reference-render bbox fit in production; naive overlay insufficient.

## Next for Claude
QA contact sheet with Nikhil. If approved: transfer binaries, wire AVATAR_ART/PET_ART + SVG fallback, production batches with gemini-3-pro-image + reference anchoring, neutral bases for tints, update VISUAL_ASSETS.md, merge only after sign-off.
