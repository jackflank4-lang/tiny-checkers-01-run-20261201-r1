import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
def P(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(f"{p}: {e}")
D=(9,7,-7,-9)
PS=[0]*64;KS=[0]*64
for i in range(64):
 r,f=i>>3,i&7
 if not(r+f)&1:
  PS[i]=8*r+(3 if 1<f<6 else 0)+(5 if r==0 else 0)+(12 if r>4 else 0)
  KS[i]=(3 if 1<f<6 else 0)+(3 if 1<r<6 else 0)
def ok(i,d):return 0<=i+d<64 and((i&7)<7 if d in(9,-7)else(i&7)>0)
def ds(p,s):return D if abs(p)==2 else(D[:2]if s>0 else D[2:])
def jp(B,i,s,h):
 o=[];p=B[i]
 for d in ds(p,s):
  m=i+d
  if not ok(i,d)or B[m]*s>=0:continue
  l=m+d
  if not ok(m,d)or B[l]:continue
  q=B[m];B[m]=0;B[i]=0;B[l]=p
  if abs(p)==1 and((s>0 and l>55)or(s<0 and l<8)):o.append(h+[l])
  else:
   z=jp(B,l,s,h+[l]);o+=z if z else[h+[l]]
  B[i]=p;B[m]=q;B[l]=0
 return o
def gn(B,s):
 c=[]
 for i,p in enumerate(B):
  if p*s>0:c+=jp(B,i,s,[i])
 if c:return c
 o=[]
 for i,p in enumerate(B):
  if p*s>0:
   for d in ds(p,s):
    j=i+d
    if ok(i,d)and not B[j]:o.append([i,j])
 return o
def ap(B,m,s):
 B=B[:];i=m[0];p=B[i];B[i]=0
 for a,b in zip(m,m[1:]):
  if abs(b-a)>9:B[(a+b)//2]=0
 j=m[-1]
 if abs(p)==1 and((s>0 and j>55)or(s<0 and j<8)):p*=2
 B[j]=p;return B
def ev(B):
 t=0;n=0
 for i,p in enumerate(B):
  if p:
   n+=1;v=100 if abs(p)==1 else 160
   t+=(v+(PS[i] if abs(p)==1 else KS[i]))if p>0 else-(v+(PS[63-i] if abs(p)==1 else KS[63-i]))
 t+=(24-n)*3 if t>0 else(-(24-n)*3 if t<0 else 0)
 return t
N=0;L=16000;T={}
def ky(B,m,s):
 v=0
 for a,b in zip(m,m[1:]):
  if abs(b-a)>9:
   q=B[(a+b)//2];v+=100 if abs(q)==1 else 160
 p=B[m[0]];W=PS if abs(p)==1 else KS
 j=m[-1];i=m[0]
 g=(W[j]-W[i])if s>0 else(W[63-j]-W[63-i])
 return(-v,-g)
class A(Exception):pass
M=100000
def qs(B,s,a,b,q,y):
 global N;N+=1
 if N>L:raise A
 ms=gn(B,s)
 if not ms:return-(M-y)
 x=s*ev(B)
 if x>=b:return b
 if x>a:a=x
 if q<=0:return a
 for m in ms:
  if abs(m[1]-m[0])<10:continue
  x=-qs(ap(B,m,s),-s,-b,-a,q-1,y+1)
  if x>=b:return b
  if x>a:a=x
 return a
def sr(B,s,d,a,b,y):
 global N;N+=1
 if N>L:raise A
 if d<=0:return qs(B,s,a,b,10,y)
 k=(tuple(B),s,d);e=T.get(k)
 if e:
  sc,fl,mv=e
  if fl==0:return sc
  if fl==1 and sc>=b:return sc
  if fl==2 and sc<=a:return sc
 else:mv=None
 ms=gn(B,s)
 if not ms:return-(M-y)
 if mv and mv in ms:ms.remove(mv);ms.insert(0,mv)
 else:ms.sort(key=lambda m:ky(B,m,s))
 ao=a;bs=-M-1;bm=ms[0]
 for m in ms:
  x=-sr(ap(B,m,s),-s,d-1,-b,-a,y+1)
  if x>bs:bs=x;bm=m
  if x>a:a=x
  if a>=b:break
 T[k]=(bs,2 if bs<=ao else(1 if bs>=b else 0),bm)
 if len(T)>300000:T.clear()
 return bs
def choose(B,s):
 ms=gn(B,s)
 if len(ms)==1:return ms[0]
 global N;N=0
 bm=ms[0]
 try:
  for d in range(1,14):
   a=-M;b=M;bs=-M-1;best=bm
   if bm in ms:ms.remove(bm);ms.insert(0,bm)
   for m in ms:
    x=-sr(ap(B,m,s),-s,d-1,-b,-a,1)
    if x>bs:bs=x;best=m
    if x>a:a=x
   bm=best
 except A:pass
 return bm
def parse(pos):
 f=pos.split();B=[0]*64
 for i,c in enumerate(f[0]):
  r=i>>2;B[r*8+(i&3)*2+(r&1)]=(0,1,2,-1,-2)[".bBwW".index(c)]
 return B,1 if f[1]=="b" else-1
def nm(m):return"".join("abcdefgh"[x&7]+str((x>>3)+1)for x in m)
def main():
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   B,s=parse(g["position"])
   g=P("/move",{"game":g["game"],"move":nm(choose(B,s))})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
if __name__=="__main__":main()
