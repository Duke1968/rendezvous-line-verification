#!/usr/bin/env python3
"""Reproduce v4 from the four release archives. Full verification is the default."""
import argparse, hashlib, os, subprocess, sys, tempfile, urllib.request, zipfile
from pathlib import Path
from fractions import Fraction as F

BASE='https://github.com/Duke1968/rendezvous-line-verification/releases/download/v4.0.0/'
ASSETS={
  "line-v4-aux.zip": [
    1224690983,
    "9011b7c8ebd6bda1df9653db6e304fc23f1dadbd00e18ce81fa463ea9d3f6f39"
  ],
  "line-v4-checks.zip": [
    148999319,
    "8f339dbdc9b2f94a4a2b11c5a76f896880bc3d766c4fc24dd5b0897e6b29fb31"
  ],
  "line-v4-main.zip": [
    1136192590,
    "19ceaaa9faf0ee281e14a60e574cfc71cc147795550d0288d018a8517e2a87b2"
  ],
  "line-v4-pre.zip": [
    1239364170,
    "18c75eeb044e5532156c38f0cfc13e4420f80abb2bed359836a0e49fdb94829a"
  ]
}

def validate(f,name):
    n,sha=ASSETS[name]
    if f.stat().st_size!=n:raise ValueError('Wrong size for '+name)
    with f.open('rb')as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=sha:
            raise ValueError('Wrong SHA-256 for '+name)

def obtain(name,download):
    f=Path.cwd()/name
    if not f.exists() and download:
        print('Downloading',name,flush=True)
        with tempfile.TemporaryDirectory(dir=f.parent)as d:
            tmp=Path(d)/'part'
            with urllib.request.urlopen(BASE+name,timeout=180)as response,tmp.open('xb')as out:
                while True:
                    block=response.read(1<<20)
                    if not block:break
                    out.write(block)
                    if out.tell()>ASSETS[name][0]:raise ValueError('Too many bytes for '+name)
            validate(tmp,name)
            os.link(tmp,f)
    else:validate(f,name)
    print('SHA-256 verified',name,flush=True)
    return f

def main():
    if not __debug__ or sys.version_info<(3,11):
        raise RuntimeError('Use Python 3.11 or later with assertions enabled.')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--download',action='store_true',help='download missing archives into the working directory')
    p.add_argument('--mode',choices=['full','upper','compact'],default='full')
    args=p.parse_args()
    L=F(37389258626479,8796093022208)
    U=F(4250668911110043857,10**18)
    assert L>F('4.250666578000050321') and U==F('4.250668911110043857')
    assert U-L<F('0.000002333109993536') and (U-L)/L<F(55,10**8)
    if args.mode=='compact':
        print('PASS arithmetic only, assuming both rational endpoints. Width',U-L)
        return
    package=obtain('line-v4-checks.zip',args.download)
    with tempfile.TemporaryDirectory()as tmp:
        folder=Path(tmp)
        with zipfile.ZipFile(package)as z:
            for name in z.namelist():
                if Path(name).name!=name or name in ['','.','..']:raise ValueError(name)
                with (folder/name).open('xb')as out:out.write(z.read(name))
        if args.mode=='full':
            for label in ['pre','aux','main']:
                (folder/(label+'.zip')).symlink_to(obtain('line-v4-'+label+'.zip',args.download))
        script='verify.py' if args.mode=='full' else 'upper.py'
        env=os.environ.copy()
        env.pop('PYTHONPATH',None)
        subprocess.run([sys.executable,'-B',script],check=True,cwd=folder,env=env)
        print('PASS',args.mode)
if __name__=='__main__':main()
