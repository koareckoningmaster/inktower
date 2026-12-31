# diff.py heard.json [limit]: the clips whose sound differs most from the text
import sys,json,re,difflib
D='영일이삼사오육칠팔구'
def num(n):
    n=int(n)
    if n==0:return '영'
    r='';u=['','만','억']
    for i in range(2,-1,-1):
        p=n//10**(4*i)%10000
        if not p:continue
        s=''
        for j,w in ((3,'천'),(2,'백'),(1,'십'),(0,'')):
            d=p//10**j%10
            if d:s+=(D[d] if d>1 or j==0 else '')+w
        r+=s+u[i]
    return r
def norm(s):
    s=re.sub(r'(\d),(\d)',r'\1\2',s);s=re.sub(r'\d+',lambda m:num(m.group()),s);return re.sub('[^가-힣]','',s)
def jamo(s):
    o=''
    for c in s:
        x=ord(c)-0xAC00;o+=chr(0x1100+x//588)+chr(0x1161+x%588//28)+(chr(0x11A7+x%28) if x%28 else '')
    return o
def score(a,b):return difflib.SequenceMatcher(None,jamo(norm(a)),jamo(norm(b)),autojunk=False).ratio()
if __name__=='__main__':
    R=json.load(open(sys.argv[1]));L=sorted((score(t,h),k,t,h) for k,(t,h) in R.items());lim=float(sys.argv[2]) if len(sys.argv)>2 else .86
    print(len(L),'clips; same or nearly the same',sum(x[0]>=.95 for x in L),'below',lim,sum(x[0]<lim for x in L))
    for s,k,t,h in L:
        if s<lim:print(round(s,2),k,'|',t,'|',h)
