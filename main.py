import json,os,sys
from urllib.request import Request,urlopen
from urllib.error import HTTPError
U=os.environ.get("MAKEFUN_ENV_URL")
def F(i):return (i%4)*2+(i//4&1)
N=[]
for i in range(32):
 r=i//4;g=F(i)
 N.append([a*4+(b-(a&1))//2 if 0<=a<8 and 0<=b<8 else -1 for a,b in((r+1,g-1),(r+1,g+1),(r-1,g-1),(r-1,g+1))])
A=[0,3,7,12,18,26,36,0];C=[0,1,3,3,3,3,1,0]
P=[A[i//4]+C[F(i)] for i in range(32)]
K=[max(0,6-int(abs(i//4-3.5)+abs(F(i)-3.5))) for i in range(32)]
T={};D=[0];B=[12000];O=[0]
class X(Exception):pass
def J(b,i,p,s,t):
 o=[]
 for d in((0,1,2,3) if p%2==0 else (0,1) if s==1 else (2,3)):
  m=N[i][d]
  if m<0:continue
  q=b[m]
  if q and (q<3)!=(s==1):
   l=N[m][d]
   if l>=0 and not b[l]:
    b[i]=0;b[m]=0;b[l]=p
    if p%2 and (l//4==7 if s==1 else l//4==0):
     b[l]=2 if s==1 else 4;o.append(t+(l,))
    else:o+=J(b,l,p,s,t+(l,))
    b[i]=p;b[m]=q;b[l]=0
 return o or ([t] if len(t)>1 else [])
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s==1):c+=J(b,i,p,s,(i,))
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s==1):
   for d in((0,1,2,3) if p%2==0 else (0,1) if s==1 else (2,3)):
    l=N[i][d]
    if l>=0 and not b[l]:o.append((i,l))
 return o
def V(b,s):
 v=0
 for i,p in enumerate(b):
  if p==1:v+=100+P[i]
  elif p==2:v+=175+K[i]
  elif p==3:v-=100+P[31-i]
  elif p==4:v-=175+K[i]
 return v if s==1 else -v
def Y(b,m):
 p=b[m[0]];b[m[0]]=0;c=[]
 for a,z in zip(m,m[1:]):
  d=(0 if z//4>a//4 else 2)+(1 if F(z)>F(a) else 0);q=N[a][d]
  if b[q]:c.append((q,b[q]));b[q]=0
 w=False
 if p%2 and (m[-1]//4==7 if p==1 else m[-1]//4==0):p=2 if p==1 else 4;w=True
 b[m[-1]]=p
 return(m[0],m[-1],p,c,w)
def Z(b,u):
 a,z,p,c,w=u;b[z]=0
 for q,v in c:b[q]=v
 b[a]=1 if p==2 and w else 3 if p==4 and w else p
def S(b,s,d,a,e,n,y):
 D[0]+=1
 if D[0]>B[0]:raise X
 if n>=40 or O[0]+y>=400:return 0
 k=(bytes(b),s,d,n if n>30 else 0);t=T.get(k);u=None
 if t:
  v,g,u=t
  if g==0:return v
  if g==1 and v>=e:return v
  if g==2 and v<=a:return v
 m=G(b,s)
 if not m:return -100000+y
 if d<=0 and abs(m[0][1]//4-m[0][0]//4)!=2:return V(b,s)
 m.sort(key=lambda z:(-(len(z)-1 if abs(z[1]//4-z[0]//4)==2 else 0),-(1 if b[z[0]]%2 and (z[-1]//4==7 if b[z[0]]==1 else z[-1]//4==0) else 0)))
 if u and u in m:m.remove(u);m.insert(0,u)
 w=-100000;g=2;q=m[0]
 for z in m:
  c=abs(z[1]//4-z[0]//4)==2;u=Y(b,z);v=-S(b,-s,d-1,-e,-a,0 if c else n+1,y+1);Z(b,u)
  if v>w:w=v;q=z
  if w>a:a=w;g=0
  if a>=e:g=1;break
 T[k]=(w,g,q)
 return w
def H(b,s,r,n,y):
 O[0]=y;D[0]=0
 def o(z):
  j=len(z)-1 if abs(z[1]//4-z[0]//4)==2 else 0
  return(-j,-(1 if b[z[0]]%2 and (z[-1]//4==7 if b[z[0]]==1 else z[-1]//4==0) else 0))
 r=sorted(r,key=o);m,v=r[0],-100000
 try:
  for d in range(1,13):
   q,w2=r[0],-100000;a=-100000
   for z in r:
    c=abs(z[1]//4-z[0]//4)==2;u=Y(b,z);x=-S(b,-s,d-1,-100000,-a,0 if c else n+1,1);Z(b,u)
    if x>w2:w2,q=x,z
    if x>a:a=x
   m,v=q,w2;r.remove(m);r.insert(0,m)
 except X:pass
 return m,v
def W(p,y):
 q=Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q) as r:return json.load(r)
 except HTTPError as e:sys.exit(f"{p}: HTTP {e.code}")
def Q(i):return "abcdefgh"[F(i)]+str(i//4+1)
def R(n):
 g="abcdefgh".index(n[0]);r=int(n[1])-1;return r*4+(g-(r&1))//2
while 1:
 g=W("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  z=g["position"].split();b=[0]*32
  for i,ch in enumerate(z[0]):b[i]={"b":1,"B":2,"w":3,"W":4}.get(ch,0)
  s=1 if z[1]=="b" else -1;nc=int(z[2])
  L=[tuple(R(x[i:i+2]) for i in range(0,len(x),2)) for x in g["legal_moves"]]
  if len(L)==1:m=L[0]
  else:
   B[0]=9000+min(4000,(24-sum(1 for p in b if p))*500)
   m,v=H(b,s,L,nc,g["plies"])
   if v<=-650:
    g=W("/resign",{"game":g["game"]});break
  g=W("/move",{"game":g["game"],"move":"".join(Q(i) for i in m)})
