# saynorm.py: say.json -> saytts.json: the text exactly as it must be spoken (numbers and signs written out in Hangul)
import json,re
S='영 일 이 삼 사 오 육 칠 팔 구'.split();N1=['','한','두','세','네','다섯','여섯','일곱','여덟','아홉'];N10=['','열','스물','서른','마흔','쉰','예순','일흔','여든','아흔']
def sino(n):
    if n==0:return '영'
    o='';
    for u,v in((100000000,'억'),(10000,'만')):
        if n>=u:q=n//u;o+=('' if q==1 and u==10000 else sino(q))+v;n%=u
    for u,v in((1000,'천'),(100,'백'),(10,'십')):
        if n>=u:q=n//u;o+=('' if q==1 else S[q])+v;n%=u
    return o+(S[n] if n else '')
def nat(n):
    if n>99:return sino(n)
    a,b=divmod(n,10);r=N10[a]+N1[b];return '스무' if n==20 else r
NAT=('시','개','시간','마리','살','잔','병','권','장','달','가지','문제','곳')   # counted with 한, 두, 세
def num(m):
    n=int(m[1].replace(',',''));r=m[2]
    if r.startswith('%'):return sino(n)+' 퍼센트'+r[1:]
    if r.startswith('천만'):return sino(n)+'천만'+r[2:]
    if r.startswith('만'):return sino(n*10000)+r[1:]
    if r.startswith('월'):return {6:'유',10:'시'}.get(n,sino(n))+r
    if r.startswith('명') and n<30:return nat(n)+' '+r
    if r.startswith(('시간',)) or (r.startswith('시') and n<=12) or r.startswith(NAT[1:]) and n<100:return nat(n)+' '+r
    return sino(n)+(' ' if r and not r.startswith(('세기','일')) else '')+r
FIX={'rq_9':'빈칸에 들어갈 가장 알맞은 것을 고르십시오.','rare_r16_k':'잖아요.','rare_r17_k':'거든요.','rare_r18_k':'더라고요.','rare_r19_k':'던데요.','rare_r20_k':'을 텐데요.','v3940_L1':'다는 말씀이시죠?'}
def norm(x):
    t=FIX.get(x['k'],x['t']);t=re.sub(r'\(([가나다라마])\)\s*',r'\1, ',t)
    if x['k'].startswith('w5'):t=re.sub(r'\s*\([㉠-㉭]\)',' …',t)
    t=re.sub(r'\([㉠-㉭]\)\s*','',t);t=t.replace('SNS','에스엔에스').replace('※','').replace('‘','').replace('’','')
    t=re.sub(r'\s*:\s*',', ',t);t=re.sub(r'(\d[\d,]*)\s*([가-힣%]*)',num,t)
    # a gap is heard as a short stop
    t=re.sub(r'\s*…\s*([.?!])?\s*$',',',t);t=re.sub(r'\s*…\s*',', ',t);t=re.sub(r'\s+',' ',t).strip(' ')
    return re.sub(r',\s*[,.]',',',t)
if __name__=='__main__':
    L=json.load(open('say.json'));O=[];C=set()
    for x in L:
        t=norm(x);O.append({**x,'t':t})
        if re.search(r'[^가-힣 .,?!]',t):C.add(t)
        elif t!=x['t'] and not x.get('gap'):print(x['k'],'|',t[:110])
    json.dump(O,open('saytts.json','w'),ensure_ascii=False);print(len(O),'odd left:',list(C)[:20])
