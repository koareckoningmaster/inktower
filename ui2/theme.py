# theme.py: turns the ink-and-bone look into the look of the unlit city. Reads the ink version, writes the new one, so it can run again at any time
import re,colorsys,sys
S=open('/home/claude/g/ui2/ink.css').read()
def conv(m):
    h=m.group(1)
    if len(h) in (3,4):f=''.join(c*2 for c in h)
    elif len(h) in (6,8):f=h
    else:return m.group(0)
    r,g,b=[int(f[i:i+2],16)/255 for i in (0,2,4)];a=f[6:] if len(f)==8 else ''
    H,L,Sa=colorsys.rgb_to_hls(r,g,b);d=H*360;warm=d>=325 or d<=62
    if max(r,g,b)-min(r,g,b)<.004:return m.group(0)                     # pure grays stay
    red=(d>=338 or d<=13) and Sa>=.42
    if red:                                                              # wine and blood become sign red and lit neon
        if L<.16:H,Sa=2/360,.7
        elif L<.30:H,Sa,L=2/360,.72,L*1.12
        elif L<.47:H,Sa,L=1/360,.68,min(.52,L*1.22)
        elif L<.72:H,Sa,L=4/360,1.,max(.60,L)
        else:H,Sa=8/360,min(1,Sa)
    elif 13<d<=62 and Sa>=.38 and .25<L<.92 and not (L>.80 and Sa<.75):  # gold becomes sodium amber
        H,Sa,L=35/360,min(.92,Sa*1.25),L
    elif warm and L<.30:H,Sa=203/360,min(.30,Sa*1.5+.10)                 # brown darkness becomes petrol
    elif warm and L<.60:H,Sa=196/360,min(.16,Sa*.75+.02)                 # brown grays become wet concrete
    elif warm and L<.93:H,Sa=40/360,Sa*.62                               # bone stays warm, a little cleaner
    else:return m.group(0)
    r,g,b=colorsys.hls_to_rgb(H,L,Sa);return '#%02x%02x%02x'%tuple(max(0,min(255,round(v*255))) for v in (r,g,b))+a
S=re.sub(r'#([0-9a-fA-F]{3,8})\b',conv,S)
def rep(a,b,n=1):
    global S
    assert S.count(a)==n,(S.count(a),a[:100]);S=S.replace(a,b)
i=S.index('*/')+2
S="/* 신호 없음 No Signal. Petrol darkness and dirty bone, with one color per meaning: neon red is the hero and attacks, teal skills, amber powers and batteries, green rust and sayings, violet what is only in his head. --u is one unit of a 1600x900 (wide) or 900x1600 (tall) stage. */"+S[i:]
a=S.index('@font-face{font-family:Hahmlet');b=S.index('\n',a)
S=S[:a]+"@font-face{font-family:DoHyeon;src:url(../font/dohyeon.woff2) format('woff2');font-weight:400 900;font-display:swap}\n@font-face{font-family:Gugi;src:url(../font/gugi.woff2) format('woff2');font-weight:400 900;font-display:swap}"+S[b:]
S=re.sub(r':root\{[^}]*\}',":root{--u:1px;--ink:#07090d;--coal:#0f151a;--char:#1a232a;--ash:#8b9698;--dust:#b4bfbe;--bone:#ebe4d5;--ox:#7a1916;--blood:#cf3230;--hot:#ff4a3c;--gold:#f0a43a;--teal:#35b5ac;--vio:#a88cf0;--neon:0 0 .12em #ff7a6a,0 0 .5em #ff3b30aa,0 0 1.2em #ff3b3066;--serif:InkEmoji,DoHyeon,PlexKR,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;--sans:InkEmoji,PlexKR,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;--ko:max(17px,calc(var(--u)*22));--sm:max(12.5px,calc(var(--u)*15));--xs:max(11px,calc(var(--u)*13))}",S,1)
S=S.replace('Hahmlet,serif','var(--serif)')   # the brush-like letters of the old world
S+=open('/home/claude/g/ui2/add.css').read()+open('/home/claude/g/ui2/add2.css').read()
open('/home/claude/g/app/css/game.css','w').write(S);print(len(S))
