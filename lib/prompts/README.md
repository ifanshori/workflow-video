# Prompt templates (private files)

`bin/plan.py` fills two text templates with data from the product, character and location JSON files:

| file | used for | placeholders |
|---|---|---|
| `lib/prompts/ugc-shot.tmpl` | one UGC shot (talking, lip-synced) | `{char_name} {char_age} {char_desc} {outfit} {product_subject} {place} {room} {product_retention} {light} {start} {act} {end} {line} {t0} {t1} {product_shape_line}` |
| `lib/prompts/joget.tmpl` | silent dance clip (motion transfer) | `{char_name} {char_desc} {outfit} {outfit_short} {product_worn} {product_short} {product_short_worn} {place} {place_short} {place_short_cap} {framing} {moves} {product_motion_line} {light} {keep}` |

They follow the MiniMax H3 reference-to-video prompt layout taught in the paid "Paket Komplit OpikPun AI v2.6.4" pack, so they are **not
distributed in this public repo** (git-ignored: `lib/prompts/*.tmpl`). Provide them one of three ways:

1. install the private overlay (`scripts/prepare-pack.sh`, see `docs/PACK-OVERLAY.md`), which copies them here;
2. write your own templates with the placeholders above (Python `str.format` syntax; literal braces must be doubled);
3. point `PROMPT_TEMPLATES_DIR` at a private folder that contains the two files.

`lib/prompts/actions.json` (our own action blocks for the shots) is public and ships with the repo.
Rules enforced by plan.py: no negative words in prompts ("no", "never", "cinematic", ...), forbidden product claims from `products/*/product.json` are rejected.
