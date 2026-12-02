#!/usr/bin/env python3
"""List, preview or install selected skills. This command never installs external tools."""
import argparse
import filecmp
import json
import os
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]

def files(path):
    if path.is_symlink() or not path.is_dir():
        raise ValueError(f'Unsafe or missing directory: {path}')
    entries = list(path.rglob('*'))
    if any(p.is_symlink() or not (p.is_file() or p.is_dir()) for p in entries):
        raise ValueError(f'Unsupported file type in {path.name}')
    return {p.relative_to(path) for p in entries if p.is_file()}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ids', nargs='*', help='Skill IDs, or "list"')
    parser.add_argument('--pack', action='append', default=[])
    parser.add_argument('--all', action='store_true')
    parser.add_argument('--apply', action='store_true', help='Install; otherwise preview')
    parser.add_argument('--dest', type=Path, default=Path(os.environ.get('CODEX_HOME') or Path.home()/'.codex')/'skills')
    args = parser.parse_args()
    catalog = json.loads((ROOT/'catalog.json').read_text())
    index = {row['id']:row for row in catalog['skills']}
    if not args.ids and not args.pack and not args.all or args.ids == ['list']:
        for row in index.values():
            print(f"{row['id']:<44} {row['category']}: {row['title']}")
        return
    wanted = set()
    def add(name):
        if name in wanted: return
        if not re.fullmatch(r'[a-z0-9-]+', name) or name not in index:
            parser.error(f'Unknown skill: {name}')
        wanted.add(name)
        for dep in index[name]['requires']: add(dep)
    for name in list(index if args.all else [])+args.ids: add(name)
    for pack in args.pack:
        if pack not in catalog['packs']: parser.error(f'Unknown pack: {pack}')
        for name in catalog['packs'][pack]: add(name)
    dest = args.dest.expanduser().absolute()
    if any(x.is_symlink() for x in [dest,*dest.parents]): parser.error('Destination contains a symlink')
    pending = []; conflicts = []
    for name in sorted(wanted):
        src = ROOT/'skills'/name; target = dest/name; sf = files(src)
        if not (src/'SKILL.md').is_file(): parser.error(f'Missing skill: {name}')
        if target.is_symlink() or (target.exists() and not target.is_dir()): conflicts.append(name)
        elif target.is_dir():
            if sf != files(target) or not all(filecmp.cmp(src/p,target/p,shallow=False) for p in sf):
                conflicts.append(name)
        else: pending.append(name)
    if conflicts: parser.error('Existing packages differ; nothing installed: '+', '.join(conflicts))
    print(f'{len(pending)} new, {len(wanted)-len(pending)} identical; target: {dest}')
    if not args.apply:
        print('Preview only. Add --apply to install.');return
    dest.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=dest,prefix='.skills-import-') as tmp:
        for name in pending: shutil.copytree(ROOT/'skills'/name,Path(tmp)/name)
        for name in pending:
            if os.path.lexists(dest/name): raise FileExistsError(dest/name)
            (Path(tmp)/name).rename(dest/name)
    print('Installed.')
if __name__ == '__main__': main()
