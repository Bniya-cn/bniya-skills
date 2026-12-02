from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]
c=json.loads((root/'catalog.json').read_text())
ids={r['id'] for r in c['skills']}
assert len(ids)==len(c['skills']) and ids=={p.name for p in (root/'skills').iterdir() if p.is_dir()}
catalog=(root/'CATALOG.md').read_text()
for r in c['skills']:
    n=r['id'];p=root/'skills'/n
    assert re.fullmatch('[a-z0-9-]+',n) and 'skills/'+n+'/SKILL.md' in catalog,n
    assert re.search('^name: '+re.escape(n)+'$',(p/'SKILL.md').read_text(),re.M) and (p/'agents/openai.yaml').is_file(),n
    assert set(r['requires'])<=ids,n
    assert r['source'].strip() and r['sourceType'].strip(),n
    line=next(line for line in catalog.splitlines() if f'(skills/{n}/SKILL.md)' in line)
    assert r['sourceType']+'：' in line,n
for names in c['packs'].values(): assert set(names)<=ids
print(f'{len(ids)} skills; catalog and dependencies OK')
