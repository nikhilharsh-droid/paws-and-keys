# Weekly Paws & Keys recap by text, on the home server

Replaces the email from the `paws-recap` Cloudflare Worker. Everything happens on the server: read the kids' saves, work out the week, have
the local model word it, check the wording, and text it through the house iMessage webhook (see `n8n-bluebubbles.md` in the server docs).

- **Saves:** read from `https://play.nikhilharsh.com/api/cloud`, the same address the game loads them from. It needs no key and the script only ever reads.
- **Opens nothing:** the script only calls out, to that address and to n8n and Ollama on the server.
- **When:** Sunday, January 3, 2027 at 10 AM Eastern, then Mondays at 7 AM. Later times on those days only retry a text that never reached n8n.
- **Never twice:** a record per week and person is made before each text. If it isn't certain that a text failed, it is not sent again.
- **Off until told otherwise:** with `"sending": "off"`, or for weeks before `first_week`, a due week is only noted and never texted later.

**Status, January 2, 2027:** installed on nvh-server and the sample reached Nikhil's phone. Nikhil chose texts to both from Sunday, January 3, so
`first_week` is `2026-12-28` there and the email is off.

## Install (as nikhil, no root needed)

1. `node --version` must say 18 or newer. If `command -v node` isn't `/usr/bin/node`, put its full path in the service file. If there is no Node, stop and say so.
2. Copy `text.mjs`, `recap.js`, `wording.js`, `lessons.js` and `package.json` to `~/services/paws-recap-text/`. Nothing to `npm install`.
3. Config, with the phone numbers, which stay in this file only:
   `mkdir -p ~/.config/paws-recap-text && (umask 077; cp config.for-server.json ~/.config/paws-recap-text/config.json)`
   Fill in both phones as `+1` and ten digits. `parent1` is Nikhil, and is who `sample_to` names. Leave `"sending": "off"`.
   Check `webhook` against `n8n-bluebubbles.md`, and use the same Ollama address as `paws-recap-words.service`.
4. Dry run: `node ~/services/paws-recap-text/text.mjs --dry`. It prints the text and sends nothing.
5. **Only when Nikhil says to text him the sample:** `node ~/services/paws-recap-text/text.mjs --sample`. It goes to `sample_to` only.
   Say whether it reached his phone. "sent" here only means the webhook accepted it.
6. Copy both `paws-recap-text.*` unit files to `~/.config/systemd/user/`, then
   `systemctl --user daemon-reload && systemctl --user enable --now paws-recap-text.timer`.
   Check with `systemctl --user list-timers | grep recap-text`. With sending off this is safe, and it should be on before Sunday 10 AM: it notes what
   that morning's email covered, so the rest of Sunday counts in the next recap.
7. Document it in his server docs repo, next to the local model's recap section and linked from `n8n-bluebubbles.md`: what it does, the
   paths above, how to switch sending on and off, and the undo steps. No phone numbers.

Logs: `journalctl --user -u paws-recap-text`. They never hold a phone number or a kid's text. Records: `~/.local/state/paws-recap-text/`.

## Switching from email to text (only on Nikhil's word, in this order)

1. He has had the sample and okayed texting both.
2. **Email off first:** the recap task removes both schedules from the `paws-recap` Worker and checks they are gone. Nothing else can start an email.
3. **Then texts on:** set `"sending": "on"`. Leave `"first_week": "2027-01-04"`, so the first text to both is Monday, January 11, and the week emailed on
   January 3 is never texted. Only if that Sunday email is switched off before 10 AM, set `first_week` to `2026-12-28` instead, and the text goes then.
4. `systemctl --user disable --now paws-recap-words.timer`, since there is no email left to word.

In that order the worst a slip can do is a missed recap, never two. To go back: sending off first, then the email schedules on again.

## Undo

`systemctl --user disable --now paws-recap-text.timer`, then delete the two unit files, `~/services/paws-recap-text`, `~/.config/paws-recap-text` and
`~/.local/state/paws-recap-text`. Take the section out of the server docs.

## Good to know

- A reply to the text is read as a house command, which is why it ends with "No need to reply."
- If a text doesn't go out, the run shows as failed in `systemctl --user --failed`. Nobody is told by text or email.
- When lessons or goals change in the game, rebuild `lessons.js` (see the README one folder up) and copy it here too.
