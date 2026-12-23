# Paws & Keys

A typing game for kids. Play it at https://nikhilharsh-droid.github.io/paws-and-keys/ or at https://play.nikhilharsh.com/.

Progress saves in each browser, so keep using the same link.

## Pictures and characters

Habitat scenes, dress-up backdrops, and Bubble Pop use 16:9 images in `assets/backdrops/`. The tab icon, home-screen icons, and the share banner live in `favicon.ico`, `apple-touch-icon.png`, and `icons/`. The kid, the pets and their items are soft clay pictures (`assets/critters/clay-*.webp`, made in Blender, scripts in `tools/clay/`) with code drawings as a backup. The kid, the pets, and the critters are drawn in `index.html` (`avatarSVG()`, `petSVG()`, and `critterSVG()`). What each file is for, and how to swap a backdrop later, is in [docs/VISUAL_ASSETS.md](docs/VISUAL_ASSETS.md).

Merging to `main` updates GitHub Pages and play.nikhilharsh.com. The play site proxies this repository and can take about 60 seconds to show a new file, because of the Cloudflare Worker cache.
