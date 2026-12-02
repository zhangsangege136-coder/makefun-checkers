import json,os,sys,urllib.request as r
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
def P(p,b):
 q=r.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with r.urlopen(q) as s:return json.load(s)
 except Exception:sys.exit(1)
N=[]
for i in range(32):
 a=i//4;c=i%4*2+a%2;t=[]
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=a+d;y=c+e;v=a+2*d;w=c+2*e
  t.append((x*4+y//2 if 0<=x<8 and 0<=y<8 else -1,v*4+w//2 if 0<=v<8 and 0<=w<8 else -1))
 N.append(t)
F=[0,0,2,4,7,11,16,0]
M=[];K=[]
for i in range(32):
 a=i//4;c=i%4*2+a%2
 M.append(F[a]+(3 if 2<=a<=5 and 2<=c<=5 else 0)-(1 if c in(0,7) else 0)+(8 if a==0 and c in(2,6) else 4 if a==0 and c==4 else 0))
 K.append(3*min(c,7-c)+min(a,7-a)-6)
W=M[::-1]
def J(b,a,i,p,c,v,o,d,f,s):
 t=False
 for x in d:
  y,z=N[i][x]
  if z<0 or b[z] or b[y] not in f:continue
  t=True;e=b[y];b[i]=0;b[y]=0;b[z]=p;g=c|1<<y;w=v+(250 if e in(2,4)else 100)
  if p in(1,3)and(z>27 if s==0 else z<4):o.append((a,z,g,1,w))
  elif not J(b,a,z,p,g,w,o,d,f,s):o.append((a,z,g,0,w))
  b[i]=p;b[y]=e;b[z]=0
 return t
def G(b,s):
 o=(1,2)if s==0 else(3,4);f=(3,4)if s==0 else(1,2);C=[];T=[]
 for i,p in enumerate(b):
  if p not in o:continue
  k=p in(2,4);d=range(4)if k else(0,1)if s==0 else(2,3)
  J(b,i,i,p,0,0,C,d,f,s)
  if not C:
   for x in d:
    y,_=N[i][x]
    if y>=0 and b[y]==0:T.append((i,y,0,1 if(y>27 if s==0 else y<4)else 0,0))
 return C or T
V=[0,100,250,-100,-250]
Z=[[0]*32,[100+x for x in M],[250+x for x in K],[-100-x for x in W],[-250-x for x in K]]
def E(b,s):
 t=0;m=0;n=0
 for i,p in enumerate(b):
  if p:t+=Z[p][i];m+=V[p];n+=1
 return(t+m*(24-n)//96)if s==0 else-(t+m*(24-n)//96)
def D(b,g):
 a,c,e,k,w=g;u=b[a];v=[];x=e
 while x:
  y=x&-x;z=y.bit_length()-1;v.append((z,b[z]));b[z]=0;x^=y
 b[a]=0;b[c]=u+1 if k and u in(1,3)else u
 return(a,c,u,v)
def Q(b,u):
 a,c,p,v=u;b[a]=p;b[c]=0
 for z,y in v:b[z]=y
T={};K1=[0]*256;K2=[0]*256;O=[0,10**9]
class A(Exception):pass
def S(b,s,d,a,be,p,q):
 O[0]+=1
 if O[0]>=O[1]:raise A
 if q>=40:return 0
 g=G(b,s)
 if not g:return-100000+p
 if d<=0 and not g[0][2]:return E(b,s)
 if d<0:d=0
 y=(bytes(b),s,q);t=T.get(y);v=-1
 if t:
  z,sc,fl,vm=t;v=vm
  if z>=d:
   if fl==0:return sc
   if fl==1 and sc>=be:return sc
   if fl==2 and sc<=a:return sc
 k=K1[p];j=K2[p]
 def o(m):
  x=m[0]*32+m[1]
  if x==v:return 1<<30
  if m[2]:return(1<<28)+m[4]*16+(8 if m[3]else 0)
  if m[3]:return 1<<27
  if x==k:return(1<<26)+2
  if x==j:return(1<<26)+1
  return 0
 g.sort(key=o,reverse=True)
 B=-100001;w=g[0][0]*32+g[0][1];a0=a
 for i,m in enumerate(g):
  u=D(b,m);n=0 if m[2]else q+1
  sc=-S(b,s^1,d-1,-be,-a,p+1,n)if i==0 else -S(b,s^1,d-1,-a-1,-a,p+1,n)
  if i and a<sc<be:sc=-S(b,s^1,d-1,-be,-a,p+1,n)
  Q(b,u)
  if sc>B:B=sc;w=m[0]*32+m[1]
  if sc>a:a=sc
  if a>=be:
   if not m[2]and not m[3]:
    x=m[0]*32+m[1]
    if K1[p]!=x:K2[p]=K1[p];K1[p]=x
   break
 T[y]=(d,B,2 if B<=a0 else 1 if B>=be else 0,w)
 return B
def X(m):
 a=(int(m[1])-1)*4+(ord(m[0])-97)//2;c=(int(m[3])-1)*4+(ord(m[2])-97)//2
 return abs(a//4-c//4)==2
def Y(b,m):
 v=[(int(m[i+1])-1)*4+(ord(m[i])-97)//2 for i in range(0,len(m),2)]
 p=b[v[0]];s=0 if p in(1,2)else 1
 for a,c in zip(v,v[1:]):
  if abs(a//4-c//4)==2:
   r1=a//4;f1=a%4*2+r1%2;r2=c//4;f2=c%4*2+r2%2;b[(r1+r2)//2*4+(f1+f2)//4]=0
 b[v[0]]=0;b[v[-1]]=p+1 if p in(1,3)and(v[-1]>27 if s==0 else v[-1]<4)else p
def R(b,s,q,Z):
 if len(Z)==1:return Z[0]
 z=[(m,0)for m in Z];B=z[0][0];O[0]=0
 for d in range(1,17):
  O[1]=10**9 if d==1 else 10000
  a=-100001
  try:
   for i,(m,_)in enumerate(z):
    c=b[:];Y(c,m);sc=-S(c,s^1,d-1,-100001,-a,1,0 if X(m)else q+1);z[i]=(m,sc)
    if sc>a:a=sc
  except A:break
  z.sort(key=lambda t:-t[1]);B=z[0][0]
  if z[0][1]>=99800:break
 return B
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=g["position"].split();b=list(map(".bBwW".index,t[0]));s=0 if t[1]=="b" else 1
  g=P("/move",{"game":g["game"],"move":R(b,s,int(t[2]),g["legal_moves"])})
