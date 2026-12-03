import json, os, re
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug rest breathe vent woohoo beside game'.split()))
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda w:w!='I' and w[0].isupper()
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=sorted(x for x in os.listdir(I) if x.endswith('.in'))[0]
c=json.load(open(os.path.join(I,f),encoding='utf-8'))

m=W(c['message']);g={w.lower() for w in m if len(w)>2}
r=[]
for h in c['history']:
 if h[:6]=='user: ' and any(len(w)>2 and w.lower() in g for w in W(h[6:])):
  r+=[w for w in W(h[6:]) if N(w) and w not in r]
n=[]
for w in m:
 if N(w) and w not in n:n.append(w)
p='Oh %s, %s!'%(c['name'],M[c['mood']])
if r:p+=' I remember %s.'%' and '.join(r)
p+=(' Tell me more about %s.'%m[0] if m else ' Tell me more.')
os.makedirs(O,exist_ok=True)
open(os.path.join(O,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':p,'remember':['noted '+x for x in n[:10]]},ensure_ascii=False)+'\n')
