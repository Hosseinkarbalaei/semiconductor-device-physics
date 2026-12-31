#!/usr/bin/env python3
"""Create separate deterministic source and offline distribution ZIPs."""
from pathlib import Path
from hashlib import sha256
import argparse, zipfile, json
from build import build

ROOT=Path(__file__).resolve().parent.parent
VERSION='0.1.0'
PREFIX=f'semiconductor-device-physics-v{VERSION}'

def allowed_source(p):
    parts=p.relative_to(ROOT).parts
    return not any(s in {'.git','dist','__pycache__','node_modules','.venv','.DS_Store'} for s in parts) and p.suffix not in {'.pyc','.pyo'} and not p.name.startswith('.env')

def archive(path, items):
    with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name,b in sorted(items):
            zi=zipfile.ZipInfo(name,date_time=(2026,12,31,0,0,0))
            zi.compress_type=zipfile.ZIP_DEFLATED
            zi.external_attr=0o100644<<16
            z.writestr(zi,b)
        assert len(z.namelist())==len(set(z.namelist()))
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None, 'ZIP corruption'
    print(path.name, path.stat().st_size, 'bytes')

def entries(paths):
    return [(p.relative_to(ROOT).as_posix(),p.read_bytes()) for p in paths]

def main():
    data,digest=build()
    out=ROOT/'dist';out.mkdir(exist_ok=True)
    source=out/f'{PREFIX}-source.zip'
    runnable=out/f'{PREFIX}-offline.zip'
    src=entries(p for p in ROOT.rglob('*') if p.is_file() and allowed_source(p))
    archive(source,[(f'{PREFIX}-source/{k}',v) for k,v in src])
    paths=[ROOT/'LICENSE',ROOT/'ASSET-INVENTORY.md',ROOT/'docs/LICENSE_SCOPE.md',ROOT/'docs/RELEASE_NOTES.md']
    paths.extend(p for d in ('python','LICENSES') for p in (ROOT/d).rglob('*') if p.is_file() and allowed_source(p))
    # README for the portable distribution, not copied source instructions.
    guide="""Semiconductor Device Physics — Offline educational edition

Extract all files. Open Semiconductor-Devices.html in a modern Chrome or Edge
with WebGL; no network or installation is required. Space/arrow keys navigate.
The python/ folder contains the independent analytical p–n companion and tests.
Run with Python 3.10+ standard library: python python/pn_depletion.py --bias -1

Original code MIT; see LICENSE, docs/LICENSE_SCOPE.md, LICENSES, and
ASSET-INVENTORY.md for the applicable scope and limitations.
"""
    offline=[('Semiconductor-Devices.html',data),('README.txt',guide.encode())]+entries(paths)
    file_hashes=''.join(f'{sha256(b).hexdigest()}  {name}\n' for name,b in sorted(offline))
    archive(runnable,offline+[('SHA256SUMS.txt',file_hashes.encode())])
    with zipfile.ZipFile(runnable) as z:
        assert sha256(z.read('Semiconductor-Devices.html')).hexdigest()==digest
    manifest=''.join(f'{sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in (source,runnable))
    (out/'SHA256SUMS.txt').write_text(manifest,encoding='utf-8')
    print(manifest,end='')
if __name__=='__main__':main()
