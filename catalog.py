"""Validate reviewed documents and rebuild the catalog. Python 3.12, standard library."""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
UID = r'DRX-[0-9]{6}'
PEER = r'peers/[A-Z]{1,16}/(?:RESULTS_INDEX|MANUSCRIPT_INDEX|REPORT)\.md'
DOC = rf'(?:{PEER}|(?:SUMMARY|RESULTS_INDEX|target|briefing|method)\.md|readings\.txt|RESULTS_INDEX\.json)'


def require(ok, label):
    if not ok:
        raise ValueError(label)


def build():
    rows = {}
    paths = ROOT / "studies"
    require(not paths.is_symlink(), "No linked directories")
    for folder in sorted(paths.iterdir()):
        name = folder.name
        require(re.fullmatch(UID,name) and folder.is_dir() and not folder.is_symlink(),name)
        actual=set()
        for f in folder.rglob('*'):
            require(not f.is_symlink(),str(f))
            if not f.is_dir():
                require(f.is_file() and f.stat().st_size<=12_000_000,str(f))
                actual.add(f.relative_to(folder).as_posix())
        m=json.loads((folder/'MANIFEST.json').read_text())
        require(m['id']==name and m['format']==1,name)
        require(set(m)<={'format','id','creator','title','license','field','parents','files','legacy'}, name)
        for k in ('creator','title','license','field'):
            val=m[k]
            require(isinstance(val,str) and val.isprintable() and 0<len(val.strip())<=240 and
                    not any(c in val for c in '<>[]|'),name+' '+k)
        files=m['files']
        require(len(files)<=64 and {'SUMMARY.md','RESULTS_INDEX.md','RESULTS_INDEX.json'}<=files.keys(),name)
        legacy=set(m.get('legacy',[]))
        require(legacy<=files.keys() and (not legacy or 103<=int(name[4:])<=109),name)
        require(actual==(set(files)-legacy)|{'MANIFEST.json'},name+' unexpected file list')
        total=0
        for path,h in files.items():
            require(re.fullmatch(DOC,path) and re.fullmatch('[a-f0-9]{64}',h),path)
            if path in legacy:
                require(re.fullmatch(PEER,path),path)
                continue
            data=(folder/path).read_bytes()
            total+=len(data)
            require(hashlib.sha256(data).hexdigest()==h and b'\0' not in data,path)
            text=data.decode('utf8')
            if path.endswith('.json'):
                json.loads(text)
        require(total<=40_000_000,name)
        rows[name]=m
    seen=set()
    def visit(uid, stack):
        require(uid in rows and uid not in stack, "Missing or circular parent "+uid)
        if uid not in seen:
            for parent in rows[uid]['parents']:
                visit(parent,stack|{uid})
            seen.add(uid)
    for uid in rows:
        visit(uid,set())
    lines=['# Research catalog','','[Exchange home](README.md) · [Submit research](CONTRIBUTING.md) · [Machine index](INDEX.json)','',
           '| Study | Field | Investigation | Prior studies |','|---|---|---|---|']
    for uid,m in rows.items():
        parents=', '.join(f'[{x}](studies/{x}/SUMMARY.md)' for x in m['parents'])
        lines.append(f"| [{uid}](studies/{uid}/SUMMARY.md) | {m['field']} | [{m['title']}](studies/{uid}/RESULTS_INDEX.md) | {parents or '—'} |")
    return {'INDEX.json':json.dumps(dict(format=1,studies=list(rows.values())),indent=2,sort_keys=True,ensure_ascii=False)+'\n',
            'CATALOG.md':'\n'.join(lines)+'\n'}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    for name,data in build().items():
        path=ROOT/name
        require(not path.is_symlink(),name)
        if args.check:
            require(path.read_text()==data,'Rebuild '+name)
        else:
            path.write_text(data)
        print(name,'OK')
