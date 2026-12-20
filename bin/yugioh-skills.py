from pathlib import Path
import argparse,json,shutil,sys
ROOT=Path(__file__).resolve().parents[1]
def registry():
 return json.loads((ROOT/'registry/vrains-skills.json').read_text(encoding='utf-8'))
def main():
 p=argparse.ArgumentParser()
 sub=p.add_subparsers(dest='command',required=True)
 l=sub.add_parser('list');l.add_argument('--deck');l.add_argument('--tier',choices=['flagship','preset'])
 i=sub.add_parser('inspect');i.add_argument('id')
 a=sub.add_parser('install');g=a.add_mutually_exclusive_group(required=True)
 g.add_argument('--skill');g.add_argument('--deck');g.add_argument('--all',action='store_true')
 a.add_argument('--target',required=True,choices=['claude','cursor','codex','gemini','generic']);a.add_argument('--dest',type=Path)
 sub.add_parser('doctor')
 args=p.parse_args();rows=registry();by={r['id']:r for r in rows}
 def resolve(r):
  return r if r['tier']=='flagship' else by[r['parent_flagship']]
 if args.command=='list':
  for r in rows:
   if (not args.deck or r['deck']==args.deck) and (not args.tier or r['tier']==args.tier):
    print(r['id'],r['tier'],r['deck'])
 elif args.command=='inspect':
  r=by[args.id]
  if r['tier']=='preset': print(json.dumps(r,indent=2))
  print((ROOT/resolve(r)['path']).read_text(encoding='utf-8'))
 elif args.command=='doctor':
  for r in rows:
   assert resolve(r)['tier']=='flagship' and (ROOT/resolve(r)['path']).is_file(),r['id']
  print('Registry and source paths OK:',len(rows))
  for target in ['claude','cursor','codex','gemini','generic']: print(target,default(target))
 else:
  selected=[r for r in rows if args.all or r['id']==args.skill or r['deck']==args.deck]
  if not selected: raise ValueError('No matching skills')
  dest=args.dest or default(args.target)
  dest.mkdir(parents=True,exist_ok=True)
  for r in selected:
   target=dest/r['id'];target.mkdir(exist_ok=True)
   content=(ROOT/resolve(r)['path']).read_text(encoding='utf-8')
   if r['tier']=='preset':
    content=content.replace('name: '+resolve(r)['id'],'name: '+r['id'],1)
    content=content.replace(next(line for line in content.splitlines() if line.startswith('description: ')), 'description: '+json.dumps(r['engineering_use_case']+' when '+r['activation_threshold'].lower()+'.'), 1)
    content=content.replace('## Steps','## Preset Focus\n\n'+r['engineering_use_case']+'. Activate when '+r['activation_threshold'].lower()+'.\n\n## Steps',1)
   path=target/'SKILL.md'
   if path.exists() and path.read_text(encoding='utf-8')!=content: raise ValueError('Refusing to overwrite '+str(path))
   path.write_text(content,encoding='utf-8')
   print('Installed',r['id'],str(path))
def default(target):
 return Path.cwd()/({'claude':'.claude/skills','cursor':'.cursor/skills','codex':'.agents/skills','gemini':'.gemini/skills','generic':'installed-skills'}[target])
if __name__=='__main__':
 try: main()
 except (KeyError,ValueError,OSError,AssertionError) as e: sys.exit('Error: '+str(e))

