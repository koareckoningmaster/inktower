# get.py T0 T1 [wait_seconds] < lines "kind/name jobid": notes the orders and fetches them as soon as they are painted (the address holds only the second of the order and its number)
import sys,os,time,datetime as D,urllib.request as U,concurrent.futures as C
B='https://d8j0ntlcm91z4.cloudfront.net/user_3NuHgdDWdGjS3hJT9yXTjGouRpF/hf_%s_%s.png';R='/home/claude/g/p/raw/'
t0,t1=[D.datetime.strptime(x,'%Y%m%d_%H%M%S') for x in sys.argv[1:3]];W=int(sys.argv[3]) if len(sys.argv)>3 else 120
L=[l.split() for l in sys.stdin if len(l.split())==2]
J=open('/home/claude/g/p/jobs.txt').read()
with open('/home/claude/g/p/jobs.txt','a') as f:
    for n,i in L:
        if i not in J:f.write(f'{n} {i}\n')
S=[t0+D.timedelta(seconds=k) for k in range(int((t1-t0).total_seconds())+1)]
def one(a):
    n,i=a
    for s in S:
        u=B%(s.strftime('%Y%m%d_%H%M%S'),i)
        try:
            with U.urlopen(U.Request(u),timeout=40) as r:d=r.read()
            p=R+n+'.png';os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'wb').write(d);return n
        except Exception as e:pass
    return None
end=time.time()+W;left=L
while left and time.time()<end:
    with C.ThreadPoolExecutor(8) as x:ok=set(filter(None,x.map(one,left)))
    left=[a for a in left if a[0] not in ok]
    if left:time.sleep(6)
print('ok',len(L)-len(left),'missing',[a[0] for a in left])
