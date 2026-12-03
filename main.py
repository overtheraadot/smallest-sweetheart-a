import json, os, re

MOOD = {'happy': 'yay', 'sad': 'hug', 'tired': 'nap', 'anxious': 'calm',
        'angry': 'vent', 'excited': 'hype', 'lonely': 'alone', 'bored': 'game'}
B = 'chatbot assistant stupid idiot dumb pathetic loser whatever'

def words(s): return re.findall(r'[^\W_]+', s)
def names(s): return [w for w in words(s) if w != 'I' and w[0].isupper()]

inp = os.getenv('MAKEFUN_INPUT_DIR', '/input')
out = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
fn = [f for f in os.listdir(inp) if f.endswith('.in')][0]
d = json.load(open(inp + '/' + fn, encoding='utf-8'))
name, mood, hist, msg = d.values()
msgw = words(msg)
msg3 = {w.lower() for w in msgw if len(w) >= 3}
rec = []
for h in hist:
    if h.startswith('user: ') and any(len(w) >= 3 and w.lower() in msg3 for w in words(h[6:])):
        rec += names(h[6:])
cands = [w for w in msgw if w.lower() not in B]
extra = cands[0] if cands else 'yes'
reply = name + ', ' + MOOD[mood] + (' ' + ' '.join(rec) if rec else '') + ' ' + extra + '.'
rem = names(msg)
open(out + '/' + fn[:-2] + 'out', 'w', encoding='utf-8').write(
    json.dumps({'reply': reply, 'remember': rem}) + '\n')
