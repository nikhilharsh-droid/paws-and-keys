#!/usr/bin/env python3
"""Words the weekly Paws & Keys recap with the local model, early Monday morning.

Asks the paws-recap Worker what to write, gives each prompt to Ollama, and hands the text back. The Worker checks every
number and lesson name. If this never runs, or the text fails the check, the 7 AM email goes out in its plain form.
Nothing is opened on the home network: this script only calls out. Standard library only.

  recap_words.py            the real run (does nothing unless the Worker says a recap is due: Mondays before 7 AM Eastern)
  recap_words.py --sample   made-up kids, any day: prints each paragraph, the time it took and the Worker's check
"""
import json, os, re, sys, time, urllib.error, urllib.request

URL = os.environ["RECAP_URL"]                      # https://.../wording
KEY = open(os.environ["RECAP_KEY_FILE"]).read().strip()
OLLAMA = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")
MODEL = os.environ.get("RECAP_MODEL", "qwen3:8b")
TRIES, WAIT, SLOW = 3, 120, 2400                   # tries per paragraph, seconds between failed calls, longest wait for the model

def call(url, body=None, headers=None, timeout=60):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data, {"Content-Type": "application/json", "User-Agent": "paws-recap-words/1", **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)

def steady(fn, what):
    for n in range(TRIES):
        try:
            return fn()
        except (OSError, ValueError) as e:         # URLError, HTTPError and timeouts are OSErrors
            if isinstance(e, urllib.error.HTTPError) and e.code in (400, 404, 409):
                sys.exit(f"{what}: the Worker said {e.code}")   # wrong key or no longer due: trying again won't help
            print(f"{what} failed ({type(e).__name__}), try {n + 1} of {TRIES}", flush=True)
            if n + 1 < TRIES: time.sleep(WAIT)
    sys.exit(f"{what}: gave up; the plain email will go out")

def write(prompt):
    r = call(OLLAMA + "/api/chat", {"model": MODEL, "stream": False, "think": False, "messages": [{"role": "user", "content": prompt}],
             "options": {"temperature": 0.4, "num_predict": 220}}, timeout=SLOW)
    return re.sub(r"<think>.*?</think>", "", r["message"]["content"], flags=re.S).strip()

def main():
    sample, auth = "--sample" in sys.argv, {"Authorization": "Bearer " + KEY}
    job = steady(lambda: call(URL + ("?sample=1" if sample else ""), headers=auth), "asking for the facts")
    if not job.get("due"):
        print("nothing due"); return
    for item in job["items"]:
        note = ""
        for n in range(TRIES):
            start = time.time()
            text = steady(lambda: write(item["prompt"] + note), "asking the model")
            res = steady(lambda: call(URL, {"week": job["week"], "items": [{"id": item["id"], "text": text}]}, auth), "handing the text back")["items"][0]
            print(f"paragraph {item['id'] + 1}, try {n + 1}: {time.time() - start:.0f} s, " + ("used" if res["ok"] else "refused: " + res["why"]), flush=True)
            if sample: print("  " + text, flush=True)
            if res["ok"]: break
            note = f"\n\nYour last try was refused because it {res['why']}. Write it again."

if __name__ == "__main__":
    main()
