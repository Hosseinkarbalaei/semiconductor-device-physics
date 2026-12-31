#!/usr/bin/env python3
"""Validate an offline artifact against the reviewed snapshot manifest."""
from pathlib import Path
import argparse, hashlib,json
ROOT=Path(__file__).resolve().parent.parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('file',type=Path,nargs='?',default=ROOT/'dist/Semiconductor-Devices.html')
a=p.parse_args()
m=json.loads((ROOT/'src/build-manifest.json').read_text('utf-8'))
b=a.file.read_bytes()
assert len(b)==m['size_bytes'], 'Artifact length mismatch'
assert hashlib.sha256(b).hexdigest()==m['sha256'], 'Artifact digest mismatch'
assert b'<!doctype html>' in b[:100].lower(), 'Missing HTML prologue'
assert b'JVBERi0' not in b, 'Unexpected embedded PDF signature'
print('PASS: exact artifact length, digest, HTML signature, no base64 PDF signature')
