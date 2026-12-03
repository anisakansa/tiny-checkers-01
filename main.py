import json,os,sys,urllib.request as U
E=os.getenv("MAKEFUN_ENV_URL")or sys.exit()
F="abcdefgh"
A=[0,0,2,4,7,11,16,0]
N=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;t=[]
 for a,b in((-1,-1),(-1,1),(1,-1),(1,1)):
  u=r+a;v=f+b;w=r+2*a;x=f+2*b
  if 0<=u<8 and 0<=v<8:t.append((u*4+v//2,w*4+x//2 if 0<=w<8 and 0<=x<8 else -1,a))
 N.append(t)
def post(p,b):
 q=U.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(q)as r:return json.load(r)
 except:sys.exit(1)
def nm(i):
 return F[(i%4)*2+(i//4)%2]+str(i//4+1)
def st(m):
 return "".join(nm(i)for i in m[0])
def gd(lg):
 return max(lg,key=len)
def ps(p):
 b=[0]*4
 for i,c in enumerate(p[:32]):
  if c!=".":b["bBwW".index(c)]|=1<<i
 return b
def gn(bm,bk,wm,wk,t):
 if t:mn,mk,on,ok=wm,wk,bm,bk;fw=-1
 else:mn,mk,on,ok=bm,bk,wm,wk;fw=1
 oc=bm|bk|wm|wk;R=[];cr=0 if t else 7
 def rc(s,mn,mk,on,ok,oc,ph,cp):
  k=(mk>>s)&1;g=0;S=1<<s
  for a,l,d in N[s]:
   if l>=0 and((on|ok)>>a&1)and not(oc>>l&1)and(k or d==fw):
    g=1;A=1<<a;L=1<<l;no=on&~A;ko=ok&~A;oo=oc^S^L^A
    if k:rc(l,mn,mk^S^L,no,ko,oo,ph+(l,),cp|A)
    elif l//4==cr:R.append((ph+(l,),cp|A,1))
    else:rc(l,mn^S^L,mk,no,ko,oo,ph+(l,),cp|A)
  if not g and cp:R.append((ph,cp,0))
 m=mn|mk
 while m:
  x=m&-m;s=x.bit_length()-1;m^=x;rc(s,mn,mk,on,ok,oc,(s,),0)
 if R:return R
 m=mn|mk
 while m:
  x=m&-m;s=x.bit_length()-1;m^=x;k=(mk>>s)&1
  for a,l,d in N[s]:
   if not(oc>>a&1)and(k or d==fw):R.append(((s,a),0,1 if a//4==cr and not k else 0))
 return R
def ap(bm,bk,wm,wk,t,m):
 p,c,cr=m;a=p[0];b=p[-1]
 u,v,w,x=(wm,wk,bm,bk)if t else(bm,bk,wm,wk)
 w&=~c;x&=~c;A=1<<a;B=1<<b
 if cr:u&=~A;v|=B
 elif(v>>a)&1:v^=A|B
 else:u^=A|B
 return(u,v,w,x)if t==0 else(w,x,u,v)
def ev(bm,bk,wm,wk,t):
 s=0;n=0;ma=0
 for b,k,v in((bm,0,100),(bk,1,250),(wm,0,-100),(wk,1,-250)):
  m=b
  while m:
   x=m&-m;i=x.bit_length()-1;m^=x;n+=1;ma+=v
   r=i//4;f=(i%4)*2+r%2
   if k:s+=v+3*(min(f,7-f)+min(r,7-r))-6
   else:
    q=r if v>0 else 7-r
    s+=v+A[q]+(3 if 1<r<6 and 1<f<6 else 0)+(8 if q==0 and f%4==2 else 0)
 s+=ma*(24-n)//96
 return(s if t==0 else -s)+3
TT={}
ND=0
BG=6000
MC=0
H=[0]*1024
K=[0]*13
class C(Exception):pass
def qs(bm,bk,wm,wk,t,a,b):
 global ND
 ND+=1
 if ND>BG:raise C
 z=gn(bm,bk,wm,wk,t)
 if not z:return -9999
 s=ev(bm,bk,wm,wk,t)
 if s>=b:return b
 if s>a:a=s
 if z[0][1]:
  for m in z:
   s=-qs(*ap(bm,bk,wm,wk,t,m),1-t,-b,-a)
   if s>a:a=s
   if a>=b:break
 return a
def sr(bm,bk,wm,wk,t,d,a,b,q):
 if q>39:return 0
 global ND
 ND+=1
 if ND>BG:raise C
 k=(bm,bk,wm,wk,t,q*(q>25));e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=b:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 if d<=0:return qs(bm,bk,wm,wk,t,a,b)
 z=gn(bm,bk,wm,wk,t)
 if not z:return -9999-d
 z.sort(key=lambda m:(m!=K[d],-H[m[0][0]*32+m[0][-1]],-m[1].bit_count(),-m[2]))
 if e and e[3]in z:z.remove(e[3]);z.insert(0,e[3])
 o=a;bv=None
 for j,m in enumerate(z):
  nq=0 if m[1] else q+1
  if j:
   s=-sr(*ap(bm,bk,wm,wk,t,m),1-t,d-1,-o-1,-o,nq)
   if o<s<b:s=-sr(*ap(bm,bk,wm,wk,t,m),1-t,d-1,-b,-a,nq)
  else:s=-sr(*ap(bm,bk,wm,wk,t,m),1-t,d-1,-b,-a,nq)
  if s>o:o=s;bv=m
  if o>=b:
   if not m[1]:H[m[0][0]*32+m[0][-1]]+=d*d;K[d]=m
   break
 fl=2 if o<=a else 1 if o>=b else 0
 TT[k]=(d,o,fl,bv)
 if len(TT)>60000:TT.clear()
 return o
def ch(bm,bk,wm,wk,t,lg,q):
 global ND,BG,MC
 MC+=1
 n=(bm|bk|wm|wk).bit_count()
 BG=12000+6000*(n<=12)+12000*(n<=8)
 BG>>=(MC>400)+(MC>800)
 ND=0;z=gn(bm,bk,wm,wk,t);bo=None
 try:
  for d in range(1,13):
   o=-30000;bb=None
   for m in z:
    nq=0 if m[1] else q+1
    s=-sr(*ap(bm,bk,wm,wk,t,m),1-t,d-1,-30000,-o,nq)
    if s>o:o=s;bb=m
   bo=bb;z.sort(key=lambda m:m!=bb)
 except C:pass
 if bo is None:return gd(lg)
 s=st(bo)
 return s if s in lg else gd(lg)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"];bm,bk,wm,wk=ps(p);t=p[33]>"b";Q=int(p[35:]);lg=g["legal_moves"]
  try:mv=lg[0]if len(lg)==1 else ch(bm,bk,wm,wk,t,lg,Q)
  except Exception:mv=gd(lg)
  g=post("/move",{"game":g["game"],"move":mv})
