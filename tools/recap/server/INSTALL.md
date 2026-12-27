# Home server half of the Paws & Keys weekly recap

A small scheduled script. Early Monday it asks the `paws-recap` Cloudflare Worker for last week's finished facts, has the local
model (qwen3:8b in Ollama) write one short paragraph per kid, and hands the text back. The Worker checks it and sends the email at
7 AM Eastern. If this half is off, late or wrong, the plain email goes out, so nothing breaks without it.

The server only calls out. Nothing new listens on the home network. The script never logs the kids' text on a real run.

## Install (as nikhil, no root needed)

1. Copy `recap_words.py` to `~/services/paws-recap-words/`.
2. Make the secret on the server and leave it there:
   `mkdir -p ~/.config/paws-recap && (umask 077; openssl rand -hex 32 > ~/.config/paws-recap/key)`
3. Print its fingerprint, which is not a secret: `tr -d '\n' < ~/.config/paws-recap/key | sha256sum | cut -d' ' -f1`
   Pass on **only that fingerprint**, never the key. It goes in the Worker's `WORDING_HASH` setting. Until then the Worker's
   address is off and the script can't connect.
4. Copy both `paws-recap-words.*` unit files to `~/.config/systemd/user/`. Change `OLLAMA_URL` if Ollama answers somewhere else.
5. Once the Worker has the fingerprint, try it with made-up kids:
   `RECAP_URL=https://paws-recap.nikhil-apps.workers.dev/wording RECAP_KEY_FILE=~/.config/paws-recap/key python3 ~/services/paws-recap-words/recap_words.py --sample`
   It prints each paragraph, how long it took, and whether the check passed.
6. Turn it on: `systemctl --user daemon-reload && systemctl --user enable --now paws-recap-words.timer`
   Check with `systemctl --user list-timers | grep recap` and `loginctl show-user nikhil -p Linger` (must be yes, or it only runs
   while someone is signed in).
7. Write it up in nvh-server-docs, next to "Local AI".

The other Ollama jobs can make it wait. It allows 40 minutes per answer and three tries, and starts at 3:40 AM to miss the 2 AM backup.

## Undo

`systemctl --user disable --now paws-recap-words.timer`, then delete the two unit files, `~/services/paws-recap-words` and
`~/.config/paws-recap`. The recap keeps going out in its plain form. Have the Worker's `WORDING_HASH` removed too.
