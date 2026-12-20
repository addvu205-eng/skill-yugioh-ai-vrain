from pathlib import Path
import json,re,math,collections,sys
ROOT=Path(__file__).resolve().parents[1]
errors=[]
def check(ok,msg):
 if not ok: errors.append(msg)
rows=json.loads((ROOT/'registry/vrains-skills.json').read_text(encoding='utf-8-sig'))
expected=json.loads((ROOT/'tests/canonical.json').read_text(encoding='utf-8-sig'))
check(len(rows)==71 and {r['canonical_name'] for r in rows}==set(expected),'Canonical coverage')
ids={r['id'] for r in rows}
check(len(ids)==71,'Duplicate IDs')
flags=[r for r in rows if r['tier']=='flagship']
flagids={r['id'] for r in flags}
check(len(flags)==18,'Flagship count')
paths=set()
descs={}
for r in rows:
 check(all(k in r for k in ['duelist','alt_style','deck','id','canonical_name','tier']),r['id']+' fields')
 check(bool(re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',r['id'])),r['id']+' ID')
 if r['tier']=='preset':
  check(r['parent_flagship'] in flagids and bool(r['activation_threshold']) and bool(r['parameter_overrides']) and bool(r['engineering_use_case']),r['id']+' preset')
for r in flags:
 path=ROOT/r['path'];paths.add(path)
 if not path.is_file():
  errors.append('Missing '+str(path));continue
 raw=path.read_bytes()
 try: s=raw.decode('ascii')
 except UnicodeDecodeError: errors.append('Non ASCII '+str(path));continue
 lines=s.splitlines()
 check(len(lines)<=150,r['id']+' length')
 check(lines[0]=='---' and lines[3]=='---',r['id']+' frontmatter')
 check(lines[1]=='name: '+r['id'] and len(r['id'])<=64,r['id']+' name')
 try: desc=json.loads(lines[2].removeprefix('description: '))
 except ValueError: desc='';errors.append(r['id']+' description')
 check(isinstance(desc,str) and 0<len(desc)<=1024,r['id']+' description length')
 descs[r['id']]=desc
 for heading in ['# ','## When to Use','## Steps','## Hard Invariants','## Proof Bar','## Gotchas']:
  check(any(l.startswith(heading) if heading=='# ' else l==heading for l in lines),r['id']+' '+heading)
check(paths==set((ROOT/'skills').rglob('SKILL.md')),'Orphan skill paths')
def tokens(s): return re.findall('[a-z0-9]+',s.lower())
docs={k:collections.Counter(tokens(v)) for k,v in descs.items()}
df=collections.Counter(t for d in docs.values() for t in d)
def vector(c):
 return {t:(1+math.log(n))*(1+math.log((1+len(docs))/(1+df[t]))) for t,n in c.items()}
vecs={k:vector(v) for k,v in docs.items()}
def cosine(a,b):
 return sum(v*b.get(k,0) for k,v in a.items())/(math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values())) or 1)
cases=json.loads((ROOT/'tests/trigger_evals.json').read_text(encoding='utf-8-sig'))
passed=0
for c in cases:
 q=vector(collections.Counter(tokens(c['prompt'])))
 scores=sorted(((cosine(q,v),k) for k,v in vecs.items()),reverse=True)
 if scores[0][1]==c['skill'] and scores[0][0]>scores[1][0]: passed+=1
 else: errors.append('Routing '+c['skill']+' -> '+scores[0][1])
check(len(cases)>=36 and {c['skill'] for c in cases}==flagids,'Trigger coverage')
print('Canonical coverage:',len({r['canonical_name'] for r in rows} & set(expected)),'/ 71 mapped')
print('Broken paths:',sum(not (ROOT/r['path']).is_file() for r in flags))
print('Schema, English-only, punctuation and line-budget lint:',len(flags) if not errors else 'see errors','/ 18')
print('Trigger routing:',passed,'/',len(cases),'passed')
print('Fatal collisions:',len(cases)-passed)
print('Errors:',len(errors))
for e in errors: print(e)
sys.exit(bool(errors))
