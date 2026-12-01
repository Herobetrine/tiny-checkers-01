# tiny-checkers-01: English draughts in <4KB. Board: 32 dark squares,
# index=r*4+c//2 (r=0 top). +1/+2 South man/king (up, crowns r=0), -1/-2 North.
S=range(32)
def SQ(i):
 r=i//4;return r,2*(i%4)+(r%2==0)
AD=[]
for i in S:
 r,c=SQ(i);d={}
 for dr in(-1,1):
  for dc in(-1,1):
   nr,nc=r+dr,c+dc
   if 0<=nr<8 and 0<=nc<8:d[dr,dc]=nr*4+nc//2
 AD.append(d)
def JM(b,i,path,out):
 u=b[i];h=0
 for(dr,dc),j in AD[i].items():
  m=b[j]
  if m and(m>0)!=(u>0)and(abs(u)==2 or dr==(-1 if u>0 else 1)):
   r,c=SQ(j);nr,nc=r+dr,c+dc
   if 0<=nr<8 and 0<=nc<8:
    l=nr*4+nc//2
    if not b[l]:
     h=1;nb=b[:];nb[i]=0;nb[j]=0
     if abs(u)==1 and nr==(0 if u>0 else 7):
      nb[l]=u*2;out.append((path+(l,),nb))
     else:
      nb[l]=u
      if not JM(nb,l,path+(l,),out):out.append((path+(l,),nb))
 return h
def moves(b,s):
 out=[]
 for i in S:
  if b[i]and(b[i]>0)==(s>0):JM(b,i,(i,),out)
 if out:return out
 for i in S:
  u=b[i]
  if u and(u>0)==(s>0):
   fd=-1 if u>0 else 1
   for(dr,dc),j in AD[i].items():
    if not b[j]and(abs(u)==2 or dr==fd):
     nb=b[:];nb[i]=0
     nb[j]=u*2 if abs(u)==1 and j//4==(0 if u>0 else 7)else u
     out.append(((i,j),nb))
 return out
def ev(b):
 t=0
 for i in S:
  u=b[i]
  if u:
   r=i//4
   if abs(u)==2:v=290
   else:
    v=100+((7-r)if u>0 else r)*5
    if r in(3,4):v+=4
    if i%4 in(1,2):v+=2
   t+=v if u>0 else -v
 return t
HT={};NN=[0];BG=[24000]
class CX(Exception):pass
def AB(b,s,d,a,be,ply):
 NN[0]+=1
 if NN[0]>BG[0]:raise CX
 ms=moves(b,s)
 if not ms:return -10000+ply
 if d<=0:
  n=sum(1 for x in b if x)
  if sum(1 for x in ms[0][1]if x)<n:d=1
  else:return s*ev(b)
 key=(tuple(b),s,d);ent=HT.get(key);tm=None
 if ent:
  v,fl,tm=ent
  if fl==0:return v
  if fl==1:a=max(a,v)
  else:be=min(be,v)
  if a>=be:return v
 a0=a;bv=-99999;bm=None
 ms.sort(key=lambda m:(len(m[0]),m[0]==tm),reverse=True)
 for path,nb in ms:
  v=-AB(nb,-s,d-1,-be,-a,ply+1)
  if v>bv:bv,bm=v,path
  if bv>a:a=bv
  if a>=be:break
 HT[key]=(bv,0 if a0<bv<be else(1 if bv>a0 else 2),bm)
 return bv
def best(b,s,lim=24000):
 BG[0]=lim;NN[0]=0;HT.clear()
 ms=moves(b,s)
 if len(ms)==1:return ms[0][0]
 bm=ms[0][0];d=1
 while d<40:
  try:
   bv=-99999;a=-99999
   ms.sort(key=lambda m:m[0]==bm,reverse=True)
   for path,nb in ms:
    v=-AB(nb,-s,d-1,-99999,-a,1)
    if v>bv:bv,bm=v,path
    if bv>a:a=bv
   d+=1
  except CX:break
 return bm
def start():
 b=[0]*32
 for i in S:
  r=i//4
  if r<3:b[i]=-1
  elif r>4:b[i]=1
 return b
def name(i):
 r,c=SQ(i);return chr(97+c)+str(8-r)
def path_str(m):return"".join(name(i)for i in m)
# protocol adapter: env at MAKEFUN_ENV_URL; POST /game {} then /move {game,move}
def play():
 import os,json,urllib.request as Q
 u=os.environ["MAKEFUN_ENV_URL"]
 def post(p,d):
  r=Q.Request(u+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
  return json.load(Q.urlopen(r))
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   p,s,_=g["position"].split()
   b=[0]*32
   for i,ch in enumerate(p):
    if ch!=".":b[28-4*(i//4)+i%4]={"b":1,"B":2,"w":-1,"W":-2}[ch]
   m=path_str(best(b,1 if s=="b" else -1,18000))
   g=post("/move",{"game":g["game"],"move":m if m in g["legal_moves"] else g["legal_moves"][0]})
if __name__=="__main__":
 import os
 if os.environ.get("MAKEFUN_ENV_URL"):play()
 else:print(path_str(best(start(),1)))
