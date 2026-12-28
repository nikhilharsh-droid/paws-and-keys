# Weekly learning recap (Worker `paws-recap`)

Emails both grown-ups a short learning recap from paws@nikhilharsh.com, Mondays about 7 AM Eastern, for the Monday to Sunday just
ended. First one: Monday, January 4, 2027. Free: one cron trigger, and mail to confirmed Email Routing addresses costs nothing.

## How it works

- `worker.js`: the schedule, sending, and the optional `/wording` address. `index.js` only re-exports it, and is what gets built.
- `recap.js`: works out each kid's week from the save and writes the plain email.
- `wording.js`: the prompt for the home server's model, and the check its text has to pass.
- `lessons.js`: lesson names, order and goals. **Made by a script.** When lessons or goals change in the game, run
  `node genlessons.mjs path/to/src/data.js > lessons.js` and upload again, or new lessons show as "lesson 61".
- `server/`: the home server's half, with install and undo steps in `server/INSTALL.md`.

**Schedule.** `0,10 11,12 * * MON` is UTC. 11:00 UTC is 7 AM Eastern in summer and 12:00 UTC is in winter; the code does nothing
before 7 AM Eastern, so clock changes need no attention.

**Never twice.** The Worker's own D1 database (`paws-recap`) has one row per week and address in `recap_sends`, claimed before
sending. An address that failed is tried again by the next firing (10 minutes, then up to an hour later). One address failing doesn't stop the other.
`recap_weeks` keeps the finished facts and any wording.

**The kids' saves are only read** (`players.data` in the shared `pawsandkeys` database). Nothing is ever written there.

**No open door.** No web address can start a send. The Worker's address was turned on 2026-12-27 for the home server's half. Only
`/wording` answers, only with the secret, and everything else is a 404. The Worker stores the secret's SHA-256, not the secret.

## How the numbers are counted

- Speed and accuracy are averages of lesson tries, leaving out replays of lessons already passed.
- The speed log doesn't say which try passed, so the code uses the game's record of eased passes and pass dates, then the first try that met the goal.
- "Tricky in lessons" uses the learning-first key counts (this week and last) once there are 100 key presses; before that, "Tricky in games"
  uses keys under 85% right in games. The lifetime `keyMiss` count is not used, because it never fades.
- Anything typed after Sunday night belongs to next week.
- "What would help" is the first rule that fits, in `help`. It never holds a number, and each kind of advice has a `type`.
- "Next lesson" and the advice come from the same place (`nextTry`), so they can't disagree. The goal shown is always for the next
  lesson; a faster speed on an easier lesson doesn't count toward it.

## The model's wording

- The model sees only two lines per kid: what happened (the high point) and the advice. No goals, averages or other scores.
- `checkText` in `wording.js` holds its paragraph to those two lines. Refused: vague phrases ("highest point"), praise, goals or
  "needs to reach" unless the advice is about a goal, advice of another kind, numbers that aren't in the first line, other lessons
  or names, "next week", and he or she.
- A refused paragraph is tried again by the server (three tries in all). If none passes, that kid's part goes out in the plain wording.
- Try it: `test/test.mjs` (kept out of the public repo, it holds saves) and the server's `--sample`, which uses three made-up kids. Neither sends email.

## Checking and undoing

- Was it sent? `SELECT * FROM recap_sends` in the `paws-recap` database.
- Pause it: remove the Worker's cron trigger. Undo it all: delete the `paws-recap` Worker and its database. The game and its Worker don't depend on either.
- Undo the last code change: Cloudflare dashboard, Workers, `paws-recap`, Deployments, roll back to the version before it.
  For the Dec 27 evening wording change that is version `31408fa2`. Rolling back code doesn't touch the database.
- Turn off only the model's wording: remove `WORDING_HASH` and turn workers.dev off. The plain email carries on.
- Send a test: set `TEST_KEY` and `TEST_WEEK` (see `wrangler.jsonc`) with a schedule a few minutes away, then put both back.
