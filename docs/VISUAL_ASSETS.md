# Visual assets

Paws & Keys keeps its art in two places: backdrop photos in `assets/backdrops/`, and the kid, gear, and pet drawings inside `index.html`. Paths are relative (`assets/backdrops/<name>.jpg`) so the same files load on GitHub Pages and on play.nikhilharsh.com.

## Backdrop files

Every file is a 16:9 JPEG (1280×720). Paint a replacement at that ratio, keep the same file name, and the scene will cover the frame without a code change.

| File | Used by |
| --- | --- |
| `assets/backdrops/clover-meadow.jpg` | Clover Meadow habitat (Critter Catch and Critter Battle) |
| `assets/backdrops/whisper-woods.jpg` | Whisper Woods habitat |
| `assets/backdrops/splash-cove.jpg` | Splash Cove habitat |
| `assets/backdrops/castle-night.jpg` | Castle Night dress-up backdrop (`castle`) and Castle Grounds habitat. Wizard Duel uses the same photo. |
| `assets/backdrops/potions-room.jpg` | Potions Room dress-up backdrop (`potions`) |
| `assets/backdrops/quidditch-pitch.jpg` | Quidditch Pitch dress-up backdrop (`pitch`) |

The other habitats (Cloud Peaks, Sunset Dunes, Glimmer Caves, Toadstool Hollow) and the other dress-up scenes still use the painted CSS gradients.

### How a photo is painted on

`photoBg(file, fallback, night)` in `index.html` stacks three layers, top to bottom:

1. A soft scrim: a darker floor and a light edge vignette, so names, badges, and the outlined characters stay easy to read on a busy photo. Night scenes (Castle Night, Castle Grounds, Wizard Duel) use a slightly stronger night scrim.
2. The JPEG, positioned at `center` and sized with `cover`.
3. The old CSS gradient. It is the last layer, so it still shows if the image file is missing.

Dress-up backdrops store that stack on `BG[].css`. Habitats store it on `HABITATS[].bg`. Wizard Duel sets the same castle stack in the `.duelarena` rule. Do not put quotes around the `url(...)`. These strings are dropped into `style=""` attributes.

### Add or replace a backdrop

1. Export a 16:9 `.jpg` and put it in `assets/backdrops/`. Use a short lowercase name with hyphens, such as `cloud-peaks.jpg`.
2. To replace a scene above, overwrite that file and keep the name.
3. To give a painted scene a photo, wrap its existing gradient with `photoBg('your-file.jpg', existingGradient)` (pass `true` as the third argument for a dark scene). For a habitat, set `bg`. For a dress-up scene, set `css` on that `BG` entry.
4. Keep the gradient. It is the fallback and the scrim still has something to sit on while the photo loads.
5. Merge to `main`. See the deployment note below.

## Character and pet shading

`avatarSVG(av, cls)` draws the kid. `gearAvatarSVG(av, eq, cls)` calls it (and hides the hat when a helmet is equipped), then adds the held item and shield. `faceSVG(av)` is the same drawing with a tighter view box for the round face in the top bar. `petSVG(pet, cls, stage)` draws every pet.

Nothing in the catalogs changed. Skin tones, hairstyles, hair colors, outfits, hats, extras, wands and other gear, all 20 pets, pet recolors, pet accessories, and the growth stages still come from the same ids. The growth overlay (`formOverlay`) is unchanged; only the body under it is lit.

Lighting is one source, from the upper left, shared across each drawing:

- **Skin.** A radial gradient (`sk`) on the head, neck, and hands, plus a soft highlight and a little shade clipped to the head.
- **Hair.** A linear gradient (`hr`) from a lighter crown to darker tips. Rainbow hair still uses its own rainbow gradient (`rb`). Two thin white strokes sit on the hair as a highlight. Hats are drawn after those strokes, so a hat still covers them.
- **Clothes.** A linear gradient (`oc`) from a lighter shoulder to a darker hem. `outfitSVG` fills the colored cloth with that gradient and still uses the flat color for straps, the hero-cape check, and the house-sweater star. A clipped sheen and a slim side shade add a fold.
- **Eyes.** Bright and sparkly eyes, and the usual pet eyes, keep a large catchlight and a smaller one.
- **Fur.** Each pet color (including a recolor) gets a radial gradient (`fur`) from a lighter chest to a darker edge. Rainbow pets still use the rainbow gradient (`prb`). A faint lower-body shade and a small forehead sheen sit on top. Ears, tails, shells, wings, and markings are the same shapes as before.
- **Ground.** An ellipse under the feet, softened with a blur filter (`ct` on the kid, `psh` on a pet).

### Unique SVG ids

Every call to `avatarSVG` or `petSVG` takes the next number from `_sid` and builds ids only for that drawing:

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

A duel, a battle, the pet picker, and Night Watch can show several drawings at once. Because each call gets new ids, `url(#sk12)` never points at another kid's gradient. Keep calling `avatarSVG()` / `petSVG()` when you need another copy. Pasting the same SVG string twice would reuse ids.

`tilePetArt` peels off the outer `<svg>` tag and keeps the `<defs>`, so home-screen tiles still find their gradients.

## Deployment

Merging to `main` publishes both places this game is played:

- **GitHub Pages** serves the repository (`.nojekyll` is in the root, so `assets/` is published as-is).
- **play.nikhilharsh.com** proxies `raw.githubusercontent.com/nikhilharsh-droid/paws-and-keys/main`. The Cloudflare Worker cache is about 60 seconds, so a new backdrop can take that long to replace the previous file.
