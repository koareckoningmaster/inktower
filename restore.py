#!/usr/bin/env python3
"""restore.py [target]: puts the working folder together again from the two branches (main in /home/claude/inktower, source here)."""
import os,sys,shutil,glob
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));G=(sys.argv[1] if len(sys.argv)>1 else '/home/claude/g').rstrip('/');M='/home/claude/inktower'
for d in os.listdir(H):
    if d.startswith('.') or d in('originals','README.md','restore.py'):continue
    s=os.path.join(H,d);shutil.copytree(s,os.path.join(G,d),dirs_exist_ok=True) if os.path.isdir(s) else shutil.copy2(s,G)
for d in os.listdir(M):
    if os.path.isdir(os.path.join(M,d)) and d not in('.git','docs','tools'):shutil.copytree(os.path.join(M,d),os.path.join(G,'app',d),dirs_exist_ok=True)
for f in os.listdir(M):
    if os.path.isfile(os.path.join(M,f)) and f not in('sw.js','README.md','LICENSES.md','.nojekyll'):shutil.copy2(os.path.join(M,f),os.path.join(G,'app'))
if os.path.isdir(M+'/docs'):shutil.copytree(M+'/docs',G+'/docs',dirs_exist_ok=True)
n=0
for f in glob.glob(H+'/originals/**/*.webp',recursive=True):
    r=os.path.relpath(f,H+'/originals')[:-5]+'.png';o=os.path.join(G,'gpt',r);os.makedirs(os.path.dirname(o),exist_ok=True)
    if not os.path.exists(o):Image.open(f).save(o);n+=1
print('ready in',G,'·',n,'pictures turned back into PNG')
