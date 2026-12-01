import os,json,http.client as C
U=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:8080').split('://')[-1].split('/')[0]
H,P=(U.split(':')+['80'])[:2]
K=[None]
def post(p,b):
 for _ in range(2):
  try:
   if not K[0]:K[0]=C.HTTPConnection(H,int(P))
   K[0].request('POST',p,json.dumps(b),{'Content-Type':'application/json'})
   r=K[0].getresponse();return json.loads(r.read())
  except Exception:K[0]=None
 raise SystemExit
def sq(f,r):return(r-1)*4+(f-(r%2==0))//2
N=[]
for i in range(32):
 r=i//4+1;f=2*(i%4)+(r%2==0);L=[]
 for dr,df in((-1,-1),(-1,1),(1,-1),(1,1)):
  a,b2=r+dr,f+df
  if 1<=a<=8 and 0<=b2<8 and(a+b2)%2:
   x=sq(b2,a);c,d=r+2*dr,f+2*df
   L.append((x,sq(d,c)if 1<=c<=8 and 0<=d<8 else-1))
  else:L.append((-1,-1))
 N.append(L)
D={1:(2,3),-1:(0,1),2:(0,1,2,3),-2:(0,1,2,3)}
def jm(b,s,i,p,pa,ca,o):
 a=0
 for d in D[p]:
  t,l=N[i][d]
  if l>=0 and b[t]*s<0 and not b[l]:
   a=1;v=b[t];n=b[:];n[t]=0;n[i]=0
   if abs(p)==1 and(l//4==7 if s>0 else l//4==0):
    n[l]=2*s;o.append((pa+(l,),ca+((t,v),)))
   else:
    n[l]=p;jm(n,s,l,p,pa+(l,),ca+((t,v),),o)
 if not a and len(pa)>1:o.append((pa,ca))
def gc(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:jm(b,s,i,p,(i,),(),o)
 if len(o)>1:o.sort(key=lambda m:(-len(m[1]),-sum(v for _,v in m[1])))
 return o
def gen(b,s):
 o=gc(b,s)
 if o:return o
 q=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in D[p]:
    t,l=N[i][d]
    if t>=0 and not b[t]:q.append(((i,t),()))
 if len(q)>1:q.sort(key=lambda m:-(m[0][1]//4 if s>0 else 7-m[0][1]//4))
 return q
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i//4+1;f=2*(i%4)+(r%2==0)
   if p==1:v=100+(r-1)*6+(8 if r==1 else 0)
   elif p==-1:v=100+(8-r)*6+(8 if r==8 else 0)
   else:v=175+8-abs(f*2-7)
   t+=v if p>0 else-v
 t+=t*(24-n)//50
 return t*s
def ap(b,m,s):
 n=b[:];p=n[m[0][0]];n[m[0][0]]=0
 for c,v in m[1]:n[c]=0
 l=m[0][-1]
 if abs(p)==1 and(l//4==7 if s>0 else l//4==0):p=2*s
 n[l]=p;return n
TT={};ND=[0];BG=20000
class A(Exception):pass
def qu(b,s,a,be,pl):
 ND[0]+=1
 if ND[0]>BG:raise A
 ms=gc(b,s)
 if not ms:
  for i,p in enumerate(b):
   if p*s>0:
    for d in D[p]:
     t,l=N[i][d]
     if t>=0 and not b[t]:return ev(b,s)
  return-10000+pl
 for m in ms:
  v=-qu(ap(b,m,s),-s,-be,-a,pl+1)
  if v>a:a=v
  if a>=be:break
 return a
def sr(b,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>BG:raise A
 if d==0:return qu(b,s,a,be,pl)
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=d:
  v=e[1]
  if e[2]==0:return v
  if e[2]==1 and v>=be:return v
  if e[2]==-1 and v<=a:return v
 ms=gen(b,s)
 if not ms:return-10000+pl
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 bs=-10**9;bm=None;a0=a
 for m in ms:
  v=-sr(ap(b,m,s),-s,d-1,-be,-a,pl+1)
  if v>bs:bs=v;bm=m
  if bs>a:a=bs
  if a>=be:break
 TT[k]=(d,bs,0 if a0<bs<be else(1 if bs>=be else-1),bm)
 return bs
def ch(b,s,ms):
 if len(ms)==1:return ms[0]
 ND[0]=0;TT.clear();o=ms[:];bm=ms[0]
 for d in range(2,13):
  try:
   sc=[];a=-10**9
   for m in o:
    v=-sr(ap(b,m,s),-s,d-1,-10**9,-a,1)
    sc.append((v,m))
    if v>a:a=v
   sc.sort(key=lambda x:-x[0]);bm=sc[0][1];o=[m for _,m in sc]
  except A:break
 return bm
def ps(z):
 p={'.':0,'b':1,'B':2,'w':-1,'W':-2}
 return[p[c]for c in z.split()[0]]
def mk(b,z):
 pa=tuple(sq(ord(z[i])-97,int(z[i+1]))for i in range(0,len(z),2))
 ca=[]
 for k in range(len(pa)-1):
  x,y=pa[k],pa[k+1]
  if abs(x//4-y//4)==2:
   fx=2*(x%4)+(x//4)%2;fy=2*(y%4)+(y//4)%2
   j=sq((fx+fy)//2,(x//4+y//4)//2+1)
   ca.append((j,b[j]))
 return(pa,tuple(ca))
def main():
 g=post('/game',{})
 while g.get('status')!='done':
  n=g['game']
  while g.get('status')=='your_move':
   ms=g.get('legal_moves')or[]
   if not ms:
    g=post('/resign',{'game':n});break
   b=ps(g['position']);s=1 if g['colour']=='black' else-1
   im=[mk(b,z)for z in ms]
   m=ch(b,s,im)
   r=post('/move',{'game':n,'move':ms[im.index(m)]})
   if 'status' not in r:r=post('/move',{'game':n,'move':ms[0]})
   g=r
  g=post('/game',{})
main()
