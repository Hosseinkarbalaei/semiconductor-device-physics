#!/usr/bin/env python3
"""Assemble the auditable release snapshot, entirely offline (Python stdlib)."""
from pathlib import Path
import argparse, base64, hashlib, json, shutil

ROOT = Path(__file__).resolve().parent.parent
def build(root=ROOT):
    manifest=json.loads((root/'src/build-manifest.json').read_text(encoding='utf-8'))
    blocks=[]
    for part in manifest['parts']:
        path=(root/part['path']).resolve()
        if not path.is_relative_to(root.resolve()):
            raise ValueError('Manifest path escapes repository')
        block=path.read_bytes()
        encoding=part.get('encoding')
        if encoding == 'base64':
            block=base64.b64encode(block)
        elif encoding is not None:
            raise ValueError('Unexpected encoding: '+encoding)
        blocks.append(block)
    data=b''.join(blocks)
    digest=hashlib.sha256(data).hexdigest()
    if len(data)!=manifest['size_bytes'] or digest!=manifest['sha256']:
        raise ValueError(f'Build differs from recorded artifact: {len(data)} bytes, {digest}. Review changes and deliberately update the manifest for a new release.')
    return data,digest

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,default=ROOT/'dist/Semiconductor-Devices.html')
    p.add_argument('--verify-only',action='store_true')
    a=p.parse_args()
    data,digest=build()
    if not a.verify_only:
        a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.write_bytes(data)
        target=a.output.parent/'python'
        if target.resolve() != (ROOT/'python').resolve():
            shutil.copytree(ROOT/'python',target,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    print(f'{digest}  Semiconductor-Devices.html ({len(data)} bytes)')
    return 0
if __name__=='__main__': raise SystemExit(main())
