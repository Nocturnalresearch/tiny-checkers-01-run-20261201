import json,os,sys,urllib.request as u,urllib.error as e
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
F="abcdefgh";M=100000;B=8000;C=400
A=(1,1,-1,-1);U=(-1,1,-1,1);S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+A[d];b=f+U[d]
  if 0<=a<8 and 0<=b<8:S[q*4+d]=a*4+b//2
  a=r+2*A[d];b=f+2*U[d]
  if 0<=a<8 and 0<=b<8:J[q*4+d]=a*4+b//2
P=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
Q=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
R=(15<<28,15)
T={};K=[0]*256;H=[0]*2048;N=0
class Z(Exception):pass
def W(x):return F[(x&3)*2+((x>>2)&1)]+str((x>>2)+1)
def j(q,a,z,d,o,t,c,p,v,n,s):
 y=0
 for i in d:
  l=J[q*4+i]
  if l<0 or(o>>l)&1:continue
  h=S[q*4+i]
  if not(t>>h)&1:continue
  y=1;f=c|1<<h
  if not z and(R[s]>>l)&1:
   x=(a,l,f)
   if x not in n:n[x]=v.append((a,l,f,1,p+(l,)))
  else:j(l,a,z,d,o&~(1<<h),t&~(1<<h),f,p+(l,),v,n,s)
 if not y and c:
  x=(a,q,c)
  if x not in n:n[x]=v.append((a,q,c,0,p))
def g(b,w,k,s):
 a=b if s==0 else w;t=w if s==0 else b;o=b|w;v=[];n={};y=[];m=a
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;z=(k>>q)&1;d=(0,1,2,3)if z else((0,1)if s==0 else(2,3))
  j(q,q,z,d,o^l,t,0,(q,),v,n,s)
  for i in d:
   u=S[q*4+i]
   if u>=0 and not(o>>u)&1:y.append((q,u,0,not z and(R[s]>>u)&1,(q,u)))
 return v or y
def Y(b,w,k,s,m):
 f,t,c,r,_=m;z=(k>>f)&1
 if s==0:b=(b&~(1<<f))|1<<t;w&=~c
 else:w=(w&~(1<<f))|1<<t;b&=~c
 k&=~c&~(1<<f)
 if r or z:k|=1<<t
 return b,w,k
def V(b,w,k,s):
 a=p=0;m=b|w
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;z=(k>>q)&1;v=200 if z else 100
  if l&b:a+=v;p+=Q[q]if z else P[q]
  else:a-=v;p-=Q[31-q]if z else P[31-q]
 t=a+p+int(a*(24-bin(b|w).count("1"))/96)
 return t if s==0 else-t
def O(v,k,s,y,t):
 def z(m):
  f,n,c,r,_=m;e=0
  if t and m[:3]==t[:3]:e+=1000000
  if c:
   e+=10000
   while c:
    l=c&-c;q=l.bit_length()-1;c^=l;e+=200 if(k>>q)&1 else 100
  if r:e+=5000
  x=f|n<<5
  if K[y*2]==x or K[y*2+1]==x:e+=1000
  return e+H[s*1024+x]
 v.sort(key=z,reverse=1)
def X(b,w,k,s,d,a,e,y,q):
 global N
 N+=1
 if N>B:raise Z
 if q>=40 or y>=C:return 0
 h=(b,w,k,s,q);t=T.get(h);v=None
 if t:
  z,n,f,m=t
  if n>=d and(f==0 or(f==1 and z>=e)or(f==2 and z<=a)):return z
  v=m
 o=g(b,w,k,s)
 if not o:return-M+y
 if d<=0 and not o[0][2]:return V(b,w,k,s)
 if y>=128:return V(b,w,k,s)
 D=max(d,0)
 O(o,k,s,y,v)
 F=-M-1;G=o[0];a0=a
 for i,m in enumerate(o):
  f,n,c,r,_=m;u,w2,k2=Y(b,w,k,s,m);p=0 if c else q+1
  if i==0:z=-X(u,w2,k2,1-s,d-1,-e,-a,y+1,p)
  else:
   z=-X(u,w2,k2,1-s,d-1,-a-1,-a,y+1,p)
   if a<z<e:z=-X(u,w2,k2,1-s,d-1,-e,-a,y+1,p)
  if z>F:F=z;G=m
  if z>a:a=z
  if a>=e:
   if not c and not r:
    x=f|n<<5
    if K[y*2]!=x:K[y*2+1]=K[y*2];K[y*2]=x
    H[s*1024+x]+=d*d+1
   break
 if len(T)>300000:T.clear()
 T[h]=(F,D,2 if F<=a0 else(1 if F>=e else 0),G)
 return F
def D(o,l,p):
 global N,C
 b=w=k=0;o=o.split()
 for i,ch in enumerate(o[0]):
  if ch=="b":b|=1<<i
  elif ch=="B":b|=1<<i;k|=1<<i
  elif ch=="w":w|=1<<i
  elif ch=="W":w|=1<<i;k|=1<<i
 s=0 if o[1]=="b" else 1
 q=int(o[2]);C=400-p
 v=g(b,w,k,s)
 if len(v)==1:return"".join(map(W,v[0][4]))
 O(v,k,s,0,None);z=v[0];r=[0]*len(v)
 for d in range(1,64):
  N=0
  try:
   a=-M-1
   for i,m in enumerate(v):
    u,w2,k2=Y(b,w,k,s,m)
    t=-X(u,w2,k2,1-s,d-1,-M-1,-a,1,0 if m[2] else q+1)
    r[i]=t
    if t>a:a=t
   r,v=map(list,zip(*sorted(zip(r,v),key=lambda x:-x[0])));z=v[0]
   if r[0]>=M-128:break
  except Z:break
 return"".join(map(W,z[4]))
def p(a,y):
 q=u.Request(E+a,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except e.HTTPError:return{"_":1}
while 1:
 g_=p("/game",{})
 if g_.get("status")=="done":break
 while g_.get("status")=="your_move":
  try:m=D(g_["position"],g_["legal_moves"],g_.get("plies",0))
  except:m=g_["legal_moves"][0]
  r=p("/move",{"game":g_["game"],"move":m})
  if"_"in r:
   m=g_["legal_moves"][0];r=p("/move",{"game":g_["game"],"move":m})
  if"_"in r:p("/resign",{"game":g_["game"]});break
  g_=r
