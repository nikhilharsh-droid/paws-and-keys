# Weekly learning recap

The grown-ups get a short learning recap by email every Monday about 7 AM Eastern, from Sunday, January 3, 2027 (the first one only; then Mondays). A separate Cloudflare Worker,
`paws-recap`, reads the saves and sends it. The game page and the game's own Worker are not involved.

Code, settings, how the numbers are counted, and how to pause or undo it: [tools/recap/README.md](../tools/recap/README.md).
**If you add lessons or change goals in the game, rebuild its lesson list** (see `lessons.js` there).
