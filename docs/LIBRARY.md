# Character / location library (lib/)

The repo ships only the **JSON metadata**. The images and ambience audio are generated per user and are git-ignored (or come in the private overlay).

## lib/characters/<id>/character.json
Fictional person (never a real one). Fields: `id name kind(ugc|joget) age fictional description face outfits{...} voice{...} image_prompt_face image_prompt_body_rule`.
- UGC: `wajah.png` (head-and-shoulders selfie, plain wall), one `badan-uN.png` per outfit (full body, EMPTY hands, plain light wall). Voice = ElevenLabs voice id + model (`eleven_v4` recommended; strip [tags] for v4).
- Joget: `wajah.png` + `still-<name>.png` (full-body still in an outfit wearing/carrying the product, in a location matching the guide brightness).
Generate the images with any image model using `image_prompt_face` / `image_prompt_body_rule` (9:16, photoreal phone photo style).

## lib/locations/<id>/location.json (+ plat.png, ambience.mp3)
`place` (sentence used in prompts), `room`/`ruang` (reverb preset), `light`, `ambience_prompt` -> `ambience.mp3` (ElevenLabs sound effect, ~10 s loop, paid call), `plat.png` = empty room photo plate (9:16). Joget locations also need `place_short` and `keep`.

## products/<slug>/product.json
See `products/example/product.json`: price (`price_text`, `price_spoken`), `features` (placeholders `{f.name}` in scripts), `subject`/`retention` (describe the product photo exactly), `forbidden_claims`, `photos.clean` (product-only photo, git-ignored).
New product category -> add an angles file like `lib/scripts/angles-soft-bag.json` and reference it with `angles:` in the manifest.

## Lessons baked into lib/prompts/actions.json
Never write "toward the phone" (she leans into the lens); for worn-on-back shots say back three-quarters to camera; end every shot still holding the product; empty hands in body pictures (a bag in the picture leaks into the render).
