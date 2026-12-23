# Visual assets

Paws & Keys keeps its art in a few places: backdrop photos in `assets/backdrops/`, app icons and the social share banner in the repo root and `icons/`, and the kid, gear, pet, and critter drawings inside `index.html`. Paths are relative (`assets/backdrops/<name>.jpg`, `icons/og.png`) so the same files load on GitHub Pages and on play.nikhilharsh.com.

## Backdrop files

Every backdrop is a 16:9 picture (1280×720). Since the December 2026 art upgrade each one has a small WebP copy (`name.webp`, about 80 KB) that the game uses; the old JPEG (`name.jpg`, about 470 KB) stays beside it. `BACKDROP_WEBP` in `index.html` lists the backdrops that have a WebP copy: a new backdrop can be a JPEG only and still works. Paint a replacement at that ratio, keep the same file name, and the scene will cover the frame without a code change.

| File | Used by |
| --- | --- |
| `assets/backdrops/clover-meadow.jpg` | Clover Meadow habitat (Critter Catch and Critter Battle) |
| `assets/backdrops/whisper-woods.jpg` | Whisper Woods habitat |
| `assets/backdrops/splash-cove.jpg` | Splash Cove habitat |
| `assets/backdrops/cloud-peaks.jpg` | Cloud Peaks habitat |
| `assets/backdrops/sunset-dunes.jpg` | Sunset Dunes habitat |
| `assets/backdrops/glimmer-caves.jpg` | Glimmer Caves habitat (night scrim) |
| `assets/backdrops/toadstool-hollow.jpg` | Toadstool Hollow habitat |
| `assets/backdrops/castle-night.jpg` | Castle Night dress-up backdrop (`castle`) and Castle Grounds habitat. Wizard Duel uses the same photo. |
| `assets/backdrops/sunny-sky.jpg` | Sunny Sky dress-up backdrop (`sky`, the default home background) |
| `assets/backdrops/meadow.jpg` | Meadow dress-up backdrop (`meadow`). Wave 2 refresh of this photo. |
| `assets/backdrops/sunset-glow.jpg` | Sunset dress-up backdrop (`sunset`) |
| `assets/backdrops/ocean-waves.jpg` | Ocean dress-up backdrop (`ocean`) |
| `assets/backdrops/candy-land.jpg` | Candy Land dress-up backdrop (`candy`) |
| `assets/backdrops/starry-night.jpg` | Starry Night dress-up backdrop (`night`, night scrim) |
| `assets/backdrops/outer-space.jpg` | Outer Space dress-up backdrop (`space`, night scrim) |
| `assets/backdrops/story-library.jpg` | Story Library dress-up backdrop (`library`) |
| `assets/backdrops/chalkboard.jpg` | Chalkboard dress-up backdrop (`chalk`, night scrim so the kid and talk bubble stay readable on the dark green board) |
| `assets/backdrops/potions-room.jpg` | Potions Room dress-up backdrop (`potions`) |
| `assets/backdrops/quidditch-pitch.jpg` | Quidditch Pitch dress-up backdrop (`pitch`) |
| `assets/backdrops/beach-day.jpg` | Beach Day dress-up backdrop (`beach`) |
| `assets/backdrops/snowy-day.jpg` | Snowy Day dress-up backdrop (`snow`) |
| `assets/backdrops/jungle.jpg` | Jungle dress-up backdrop (`jungle`) |
| `assets/backdrops/coral-reef.jpg` | Coral Reef dress-up backdrop (`reef`). Wave 2 refresh of this photo. |
| `assets/backdrops/city-lights.jpg` | City Lights dress-up backdrop (`city`, night scrim) |
| `assets/backdrops/great-hall.jpg` | Great Hall dress-up backdrop (`greathall`, night scrim) |
| `assets/backdrops/sticker-wall.jpg` | Sticker Wall dress-up backdrop (`stickerwall`) |
| `assets/backdrops/keyboard-city.jpg` | Keyboard City dress-up backdrop (`keytown`, night scrim) |
| `assets/backdrops/volcano-island.jpg` | Volcano Island dress-up backdrop (`volcano`). Wave 2 refresh of this photo. |
| `assets/backdrops/northern-lights.jpg` | Northern Lights dress-up backdrop (`aurora`, night scrim) |
| `assets/backdrops/shooting-stars.jpg` | Shooting Stars dress-up backdrop (`shootstars`, night scrim) |
| `assets/backdrops/quiz-show.jpg` | Quiz Show dress-up backdrop (`quizshow`, night scrim) |
| `assets/backdrops/bubbles.jpg` | Bubble Pop mini-game (`.bubbles-bg`) |

### How a photo is painted on

`photoBg(file, fallback, night)` in `index.html` stacks three layers, top to bottom:

1. A soft scrim: a darker floor and a light edge vignette, so names, badges, and the outlined characters stay easy to read on a busy photo. Night scenes (Castle Night, Castle Grounds, Wizard Duel, Glimmer Caves, Great Hall, Starry Night, Outer Space, City Lights, Keyboard City, Northern Lights, Shooting Stars, Quiz Show, and Chalkboard) use a slightly stronger night scrim.
2. The JPEG, positioned at `center` and sized with `cover`.
3. The old CSS gradient. It is the last layer, so it still shows if the image file is missing.

Dress-up backdrops store that stack on `BG[].css`. Habitats store it on `HABITATS[].bg`. Wizard Duel sets the same castle stack in the `.duelarena` rule. Bubble Pop uses the same three-layer stack on `.bubbles-bg`, with a lighter floor scrim so the letter bubbles stay easy to read. Do not put quotes around the `url(...)`. These strings are dropped into `style=""` attributes.

### Add or replace a backdrop

1. Export a 16:9 `.jpg` and put it in `assets/backdrops/`. Use a short lowercase name with hyphens, such as `cloud-peaks.jpg`.
2. To replace a scene above, overwrite that file and keep the name.
3. To give a painted scene a photo, wrap its existing gradient with `photoBg('your-file.jpg', existingGradient)` (pass `true` as the third argument for a dark scene). For a habitat, set `bg`. For a dress-up scene, set `css` on that `BG` entry.
4. Keep the gradient. It is the fallback and the scrim still has something to sit on while the photo loads.
5. Merge to `main`. See the deployment note below.

## Painted critters (December 2026)

Each critter form has a painted picture: `assets/critters/{id}-{form}.webp` (form 0 = first form, 1 and 2 = evolved), 320×320
with a see-through background, about 23 KB, 180 in all. `critterSVG()` puts the picture in place of the drawn body
(`<g>` group) inside the same 120×120 `<svg>`, so every size, silhouette (`.cr.sil`) and animation rule still applies; the
ground shadow, evolution glow and sparkles are still drawn in code. `CRITTER_ART` lists the critters that have pictures:
a critter not in it (a new one) keeps its drawing. When the page starts it loads `mossbun-0.webp` once; if that fails
(a host that doesn't serve the pictures), every critter keeps its drawing. Pictures load only when a critter is shown.

How they were made (so new critters can match): `tools/art/`. `pk_ref.js` draws each form with the game's own code
(the body alone, for position, and the whole critter on white, as the reference); `orgen.py` asks OpenRouter for a
repaint (model `google/gemini-nano-banana-3`, about $0.04 a picture; the backdrops used `google/gemini-3.1-flash-image`,
about $0.07) with the prompts in `pk_prompts.py`; `pk_cut.py` removes the white background and fits the critter into
the spot its drawing used. The OpenRouter key is read from the server's private env file, never from this repo, and
every call's cost is logged. All art is original: prompts ask the model to keep the game's own designs and not
resemble any existing creature.

## Soft clay kids, pets and gear (December 2026)

The kid, all dress-up items, the 20 pets and the gear on the player are small stacks of 3D clay pictures, made once in
Blender (free, no paid image service) and saved as `assets/critters/clay-*.webp` (804 files, about 5 MB in all; a page
loads only the ones it shows). They sit in `assets/critters/` because the play.nikhilharsh.com Worker already serves
`.webp` from there. File names must be lower case, or that Worker refuses them.

- `CLAY` in `index.html` lists every picture: its place in the drawing's box and its layer. `clayImg(name, color)` turns
  one entry into an `<image>`; the file is `clay-{name}.webp`, or `clay-{name}-{color}.webp` when it comes in colors.
- The clay code replaces `avatarSVG`, `petSVG` and `gearAvatarSVG` with versions that stack those pictures in the same
  boxes (kid 200x244, pet 120x120, gear 48x48), so every size, animation and screen works as before. Ids in the catalogs
  and in saves did not change.
- The old drawings are still there. When the page starts it loads `clay-head-s3.webp` once; if that fails, everything
  goes back to the drawings described below. An item with no clay picture also needs its drawing, so keep both.
- To add an item: model it in `tools/clay/` (`avatar.py`, `pets.py` or `gear.py`; `eng.py` holds the camera, light and
  clay material), run it with `CLAYOUT=dir SAMPLES=40 python3 avatar.py name`, then
  `CLAYOUT=dir python3 export.py OUT/clay`, which writes the pictures and a new `clay-list.js` for `CLAY`.
  Needs `pip install bpy numpy pillow`.
- To go back to the drawings only: revert the commit that changed `index.html`. The pictures can stay.

## Soft clay critters, bench icons and broom (December 2026)

All 67 critters in all three forms are clay pictures too: `assets/critters/clay-cr_{id}-{form}.webp` (201 files, about 3.5 MB),
plus `clay-q_broom.webp` and `clay-q_snitch.webp`. The second clay block in `index.html` replaces `critterSVG` and `gearSVG`:
the ground shadow, evolution glow, sparkles and shiny colors are still added in code, so shiny critters need no pictures of
their own. Bench icons reuse the gear pictures; a helmet's icon is the worn helmet, cropped.

- The order of what shows is: clay picture, then the painted picture (above), then the drawing. The start-up test file is
  `clay-cr_mossbun-0.webp`. A new critter with no clay picture just uses the next one down.
- `tools/clay/critters.py` builds every critter from the same attributes the game uses (`critters.json` is a dump of
  `CRITTERS` with each form's changes) plus `KIND`, which says what animal or plant parts it gets. Hippogriff, Humplet, Niffler and
  Qwertle have builders of their own (`quad`, `digger`, `keyturtle`). `quid.py` makes the broom and ball. After
  `export.py`, `merge.py` adds the new pictures and places to `CLAY`.
- To go back to the painted critters: revert the commit that added this block to `index.html`.

## Character, pet, and critter shading

`avatarSVG(av, cls)` draws the kid. `gearAvatarSVG(av, eq, cls)` calls it (and hides the hat when a helmet is equipped), then adds the held item and shield. `faceSVG(av)` is the same drawing with a tighter view box for the round face in the top bar. `petSVG(pet, cls, stage)` draws every pet. `critterSVG(c, cls)` draws every critter in Critter Catch, Critter Battle, the Critter Book, and the home tiles.

Nothing in the catalogs changed. Skin tones, hairstyles, hair colors, outfits, hats, extras, wands and other gear, all 20 pets, pet recolors, pet accessories, the growth stages, and every critter species, color, pattern, ear, tail, wing, and evolution form still come from the same ids. The growth overlay (`formOverlay`) is unchanged; only the body under it is lit.

Lighting is one source, from the upper left, shared across each drawing:

- **Skin.** A radial gradient (`sk`) on the head, neck, and hands, plus a soft highlight and a little shade clipped to the head.
- **Hair.** A linear gradient (`hr`) from a lighter crown to darker tips. Rainbow hair still uses its own rainbow gradient (`rb`). Two thin white strokes sit on the hair as a highlight. Hats are drawn after those strokes, so a hat still covers them.
- **Clothes.** A linear gradient (`oc`) from a lighter shoulder to a darker hem. `outfitSVG` fills the colored cloth with that gradient and still uses the flat color for straps, the hero-cape check, and the house-sweater star. A clipped sheen and a slim side shade add a fold.
- **Eyes.** Bright and sparkly eyes, and the usual pet and critter eyes, keep a large catchlight and a smaller one.
- **Fur.** Each pet color (including a recolor) gets a radial gradient (`fur`) from a lighter chest to a darker edge. Rainbow pets still use the rainbow gradient (`prb`). A faint lower-body shade and a small forehead sheen sit on top. Ears, tails, shells, wings, and markings are the same shapes as before.
- **Critters.** Each critter body (and any ears, claws, or spike tail that used the body color) gets a radial gradient (`cfur`) from a lighter upper-left to a darker edge. A clipped forehead sheen and a lower-body shade sit on top. Patterns, bellies, gems, crowns, mushroom caps, leaves, and the other species marks keep their own colors. The usual round eyes pick up a second catchlight; sparkle eyes already had two. Sleepy eyes stay closed lines.
- **Ground.** An ellipse under the feet, softened with a blur filter (`ct` on the kid, `psh` on a pet, `csh` on a critter).

### Unique SVG ids

Every call to `avatarSVG`, `petSVG`, or `critterSVG` takes the next number from `_sid` and builds ids only for that drawing:

| Prefix | What it is |
| --- | --- |
| `sk` | Skin radial gradient |
| `hr` | Hair linear gradient (skipped for rainbow hair) |
| `rb` | Rainbow hair gradient |
| `oc` | Outfit linear gradient |
| `hd` | Head clip for the skin shade |
| `bd` | Body clip for the cloth sheen |
| `ct` | Contact-shadow blur on the kid |
| `cl` | Outfit pattern clip (stripes, pajamas, and the other patterned clothes) |
| `fur` | Pet fur radial gradient (skipped for a rainbow pet) |
| `prb` | Rainbow pet gradient |
| `psh` | Contact-shadow blur on the pet |
| `mw`, `aura` | Wing and aura gradients from a pet's growth stage |
| `gc` | Shield clip, minted when that shield is drawn |
| `cfur` | Critter body radial gradient |
| `crc` | Critter body clip for belly, pattern, and light |
| `csh` | Contact-shadow blur on the critter |
| `cau` | Critter evolution aura, minted when that form is drawn |

A duel, a battle, the pet picker, Critter Catch, Critter Battle, and Night Watch can show several drawings at once. Because each call gets new ids, `url(#sk12)` never points at another kid's gradient, and `url(#cfur40)` never points at another critter's fill. Keep calling `avatarSVG()` / `petSVG()` / `critterSVG()` when you need another copy. Pasting the same SVG string twice would reuse ids.

`tilePetArt` peels off the outer `<svg>` tag and keeps the `<defs>`, so home-screen tiles still find their gradients. `tileCritterArt` keeps the whole `critterSVG` drawing, including its `<defs>`.

## App icons and share banner

The browser tab, home-screen icon, and link preview use these files. Keep the same names and pixel sizes when you replace them.

| File | Size | Used by |
| --- | --- | --- |
| `favicon.ico` | 16×16, 32×32, and 48×48 | Browser tab (`index.html`) |
| `apple-touch-icon.png` | 180×180 | iOS home screen (`index.html`) |
| `icons/icon-192.png` | 192×192 | Web app manifest |
| `icons/icon-512.png` | 512×512 | Web app manifest, including the maskable icon |
| `icons/og.png` | 1200×630 | Open Graph and Twitter share preview (`og:image` in `index.html`) |

Wave 2 replaced the flat paw icons and the old share banner with the painted paw icon and the castle meadow banner.

## Deployment

Merging to `main` publishes both places this game is played:

- **GitHub Pages** serves the repository (`.nojekyll` is in the root, so `assets/` is published as-is).
- **play.nikhilharsh.com** serves only the file types its Worker (`pawsandkeys`) allows: before the WebP backdrops and critter pictures can work there, that Worker must serve `.webp` from `assets/backdrops/` and `assets/critters/` (see the art upgrade notes). Without it, critters keep their drawings and backdrops show their gradient.
- **play.nikhilharsh.com** proxies `raw.githubusercontent.com/nikhilharsh-droid/paws-and-keys/main`. The Cloudflare Worker cache is about 60 seconds, so a new backdrop can take that long to replace the previous file.
