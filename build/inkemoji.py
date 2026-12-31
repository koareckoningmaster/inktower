# inkemoji.py: a small one-color font with only the signs that the study texts use, so they look printed and not like colored stickers.
# needs: npm i @fontsource/noto-emoji (SIL Open Font License), pip install fonttools brotli.   python3 inkemoji.py path/to/noto-emoji-emoji-500-normal.woff2
# run it again after texts with new signs were added; then put the printed list into the @font-face rule "InkEmoji" in css/game.css
import sys,glob,os,subprocess
from fontTools.ttLib import TTFont
A='/home/claude/g/app/';src=sys.argv[1];cps={ord(c) for f in [A+'data/study.json']+glob.glob(A+'js/*.js') for c in open(f,encoding='utf-8').read()}
cps={o for o in cps if 0x1F000<=o<=0x1FAFF or 0x2600<=o<=0x27BF or 0x2B00<=o<=0x2BFF};cm=TTFont(src).getBestCmap();have=sorted(c for c in cps if c in cm)
subprocess.run(['pyftsubset',src,'--unicodes='+','.join(f'U+{c:X}' for c in have+[0x200D]),'--flavor=woff2','--layout-features=*','--output-file='+A+'font/inkemoji.woff2'],check=True)
print(len(have),'signs,',os.path.getsize(A+'font/inkemoji.woff2'),'bytes');print('unicode-range:U+200D,'+','.join(f'U+{c:X}' for c in have))
