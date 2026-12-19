# OpenRouter image generation for the Paws & Keys art upgrade. Never prints the key.
# usage: orgen.py JOBS.json  (list of {key, model, prompt, refs:[paths], aspect, out})
import json, sys, os, base64, time, urllib.request, concurrent.futures as cf, threading
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = S + '/pk/spend.jsonl'; CAP = float(os.environ.get('CAP', '15'))
key = [l.split('=', 1)[1].strip().strip('"\'') for l in open(os.path.expanduser('~/.config/openrouter/.env')) if 'OPENROUTER_API_KEY=' in l][0]
lock = threading.Lock()
def spent():
    return sum(json.loads(l).get('cost') or 0 for l in open(LOG)) if os.path.exists(LOG) else 0.0
def b64(p):
    mt = 'image/png' if p.endswith('.png') else 'image/jpeg' if p.endswith(('.jpg', '.jpeg')) else 'image/webp'
    return f'data:{mt};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def run(j):
    if os.path.exists(j['out']): return {'key': j['key'], 'skip': True}
    with lock:
        if spent() + j.get('est', 0.08) > CAP: return {'key': j['key'], 'error': 'cap'}
    content = [{'type': 'text', 'text': j['prompt']}] + [{'type': 'image_url', 'image_url': {'url': b64(p)}} for p in j.get('refs', [])]
    body = {'model': j['model'], 'messages': [{'role': 'user', 'content': content}], 'modalities': ['image', 'text'], 'usage': {'include': True}}
    if j.get('aspect'): body['image_config'] = {'aspect_ratio': j['aspect']}
    t0 = time.time()
    for attempt in range(2):
        try:
            req = urllib.request.Request('https://openrouter.ai/api/v1/chat/completions', data=json.dumps(body).encode(),
                headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json', 'X-Title': 'family-art'})
            r = json.load(urllib.request.urlopen(req, timeout=180)); break
        except urllib.error.HTTPError as e:
            r = {'error': e.code, 'body': e.read().decode()[:300]}
            if e.code in (402, 403): break
        except Exception as e: r = {'error': str(e)[:200]}
    u = r.get('usage') or {}
    rec = {'key': j['key'], 'model': j['model'], 'id': r.get('id'), 'cost': u.get('cost'), 'prompt_tokens': u.get('prompt_tokens'), 'completion_tokens': u.get('completion_tokens'), 'secs': round(time.time() - t0, 1)}
    try:
        url = r['choices'][0]['message']['images'][0]['image_url']['url']
        os.makedirs(os.path.dirname(j['out']), exist_ok=True)
        open(j['out'], 'wb').write(base64.b64decode(url.split(',', 1)[1]))
    except Exception:
        rec['error'] = r.get('error') or 'no image'; rec['body'] = (r.get('body') or str(r.get('choices', ''))[:200])
    with lock: open(LOG, 'a').write(json.dumps(rec) + '\n')
    return rec
jobs = json.load(open(sys.argv[1])); n = int(os.environ.get('PAR', '4'))
with cf.ThreadPoolExecutor(n) as ex:
    for rec in ex.map(run, jobs):
        if not rec.get('skip'): print(rec.get('key'), rec.get('model', '').split('/')[-1], rec.get('cost'), rec.get('completion_tokens'), rec.get('secs'), rec.get('error', ''), flush=True)
print('total spent so far: $%.4f' % spent())
