#!/usr/bin/env python3
"""mksource.py [part ...]: copies the working files into the branch `source` (folder /home/claude/srcrepo).
   Parts: code, art, clips, music. Big pictures are stored as WebP (quality 94); restore.py turns them back into PNG."""
import os,sys,shutil,glob,hashlib
from PIL import Image
G='/home/claude/g/';D='/home/claude/srcrepo/'
def cp(src,dst):
    os.makedirs(os.path.dirname(dst),exist_ok=True)
    if not os.path.exists(dst) or os.path.getsize(dst)!=os.path.getsize(src) or open(dst,'rb').read()!=open(src,'rb').read():shutil.copyfile(src,dst)
def tree(pats,skip=()):
    n=0
    for p in pats:
        for f in glob.glob(G+p,recursive=True):
            r=os.path.relpath(f,G)
            if os.path.isfile(f) and '__pycache__' not in r and not any(x in r for x in skip):cp(f,D+r);n+=1
    return n
def code():
    # scripts, recipes, notes. No signed links and no recorded originals of the sound service (its rules do not allow passing them on by themselves)
    print('code',tree(['build/*.js','build/*.py','build/*.sh','build/*.json','build/fix/*','build/tts1/*.mp3','gpt/*.py','gpt/*.json','anim/*.py','anim/*.sh','anim/*.json','sfx/*.py','sfx/giant/*.json','sfx/giant/*.flac','music/*.py','music/songs_src.json','site/*','t/*.py','t/*.js','t/*.mjs','t/*.sh','lint/package.json','lint/eslint.config.mjs','art/*.js','art2/*.js','art2/*.txt','art2/refs.json','art3/*.js','art3/refs.json','art/pack/**/*.md','art/pack/**/*.txt','art2/pack/**/*.md','art2/pack/**/*.txt','art3/pack/**/*.md','art3/pack/**/*.txt','sheetsrc/**/*.webp','vfx/*.py','asr/*.py','moved/*'],
        skip=('study_before','lab_decks','music/dl.sh','sessions.txt','__pycache__')))
def world():
    """the new world (December 31, 2026): prompts, tools, interface styles, films, and every painting as WebP"""
    print('world',tree(['p/prompts/*','p/tools/*.py','p/tools/*.json','p/*.py','live/*.py','live/scenes.json','live/v/*.mp4','ui2/*.css','ui2/*.py','ui2/ui.js','music/songs_new.json','music/pick.json','music/ost.json','music/lib/round*.json']))
    from concurrent.futures import ThreadPoolExecutor
    L=[]
    for f in sorted(glob.glob(G+'p/raw/**/*.png',recursive=True)):
        o=D+'originals/w2/'+os.path.relpath(f,G+'p/raw')[:-4]+'.webp'
        if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f):L.append((f,o))
    def one(q):
        os.makedirs(os.path.dirname(q[1]),exist_ok=True);im=Image.open(q[0]);im.thumbnail((2048,2048),Image.LANCZOS);im.save(q[1],'WEBP',quality=84,method=4)
    with ThreadPoolExecutor(2) as ex:list(ex.map(one,L))
    print('paintings',len(L))
def art():
    n=0;have=set()
    for f in sorted(glob.glob(G+'gpt/src/*.png')):
        o=D+'originals/src/'+os.path.basename(f)[:-4]+'.webp';have.add(os.path.basename(f))
        if not os.path.exists(o):os.makedirs(os.path.dirname(o),exist_ok=True);Image.open(f).save(o,'WEBP',quality=94,method=4);n+=1
    for f in sorted(glob.glob(G+'gpt/p3/**/*.png',recursive=True)):
        if os.path.basename(f) in have:continue
        o=D+'originals/p3/'+os.path.relpath(f,G+'gpt/p3')[:-4]+'.webp'
        if not os.path.exists(o):os.makedirs(os.path.dirname(o),exist_ok=True);Image.open(f).save(o,'WEBP',quality=94,method=4);n+=1
    print('pictures',n)
def clips():print('clips',tree(['anim/v/*.mp4']))
def music():print('songs',tree(['music/raw/*.mp3']))
for p in sys.argv[1:] or ['code','world','art','clips','music']:globals()[p]()
