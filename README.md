# Paws & Keys

A typing game for kids. Play it at https://nikhilharsh-droid.github.io/paws-and-keys/ or at https://play.nikhilharsh.com/.

Progress saves in each browser, so keep using the same link.

## Pictures and characters

Habitat scenes, Castle Night, the Potions Room, and the Quidditch Pitch use 16:9 images in `assets/backdrops/`. The kid and the pets are drawn in `index.html` (`avatarSVG()` and `petSVG()`). What each file is for, and how to swap a backdrop later, is in [docs/VISUAL_ASSETS.md](docs/VISUAL_ASSETS.md).

Merging to `main` updates GitHub Pages and play.nikhilharsh.com. The play site proxies this repository and can take about 60 seconds to show a new file, because of the Cloudflare Worker cache.
