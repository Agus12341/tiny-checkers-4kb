import json,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
DR=(1,1,-1,-1);DF=(-1,1,-1,1);ST=[];JU=[];PM=[];PK=[]
CR=(15<<28,15);AD=(0,0,2,4,7,11,16,0);KV=130;NB=13000
for s in range(32):
 r,f=s>>2,((s&3)<<1)|(s>>2&1)
 for d in range(4):
  a,b=r+DR[d],f+DF[d]
  ST.append(a*4+(b>>1)if 0<=a<8 and 0<=b<8 else -1)
  a2,b2=a+DR[d],b+DF[d]
  JU.append(a2*4+(b2>>1)if 0<=a2<8 and 0<=b2<8 else -1)
 m=AD[r]-(f in(0,7))
 if 2<=r<=5 and 2<=f<=5:m+=3
 if r==0:m+=8 if f in(2,6)else 4 if f==4 else 0
 PM.append(m);PK.append(3*(min(f,7-f)+min(r,7-r))-6)
NM=["abcdefgh"[((s&3)<<1)|(s>>2&1)]+str(s//4+1)for s in range(32)]
def JMP(st,s,kg,oc,th,tk,out,pth):
 z=0
 for d in range(GA,GB+1):
  t=JU[s*4+d]
  if t<0 or oc>>t&1:continue
  md=ST[s*4+d]
  if not th>>md&1:continue
  z=1;nt=tk|1<<md
  if not kg and CR[SD]>>t&1:out.append((st|t<<5|1<<10,nt,pth+(t,)))
  else:JMP(st,t,kg,oc&~(1<<md),th&~(1<<md),nt,out,pth+(t,))
 if not z and tk:out.append((st|s<<5,tk,pth))
def pcs(us):
 m=us
 while m:
  x=m&-m;s=x.bit_length()-1;m^=x;kg=K>>s&1
  yield s,kg,(0,3)if kg else(0,1)if SD==0 else(2,3)
def gen():
 global GA,GB
 us,th=(B,W)if SD==0 else(W,B);oc=us|th;out=[]
 for s,kg,(a,b) in pcs(us):
  GA,GB=a,b;JMP(s,s,kg,oc&~(1<<s),th,0,out,(s,))
 if out:return out
 for s,kg,(a,b) in pcs(us):
  for d in range(a,b+1):
   t=ST[s*4+d]
   if t>=0 and not oc>>t&1:out.append((s|t<<5|((not kg and CR[SD]>>t&1)<<10),0,(s,t)))
 return out
def ev():
 s=mt=0
 for m,sg in((B,1),(W,-1)):
  while m:
   x=m&-m;q=x.bit_length()-1;m^=x;qq=q if sg>0 else 31-q
   if K>>q&1:s+=sg*(KV+PK[qq]);mt+=sg*KV
   else:s+=sg*(100+PM[qq]);mt+=sg*100
 s+=int(mt*(24-B.bit_count()-W.bit_count())/96)
 return s if SD==0 else -s
def mk(pv,cp):
 global B,W,K,SD,Q,GP
 UN.append((B,W,K,Q))
 f,t=pv&31,pv>>5&31;wk=K>>f&1
 if SD==0:B=B^(1<<f)|(1<<t);W&=~cp
 else:W=W^(1<<f)|(1<<t);B&=~cp
 K&=~cp
 if wk:K=K&~(1<<f)|(1<<t)
 elif pv>>10&1:K|=1<<t
 Q=0 if cp else Q+1;SD^=1;GP+=1
def un():
 global B,W,K,SD,Q,GP
 B,W,K,Q=UN.pop();SD^=1;GP-=1
def ok(z,tm,pl):
 p,c=z[0],z[1]
 if tm and (p,c)==tm:return 6000000
 if c:return 5000000+(c.bit_count()*4+(c&K).bit_count())*2+(p>>10&1)
 if p>>10&1:return 4000000
 if KL[pl][0]==(p,c):return 3000000
 return 0
def ng(d,al,be,pl):
 global ND,AB
 ND+=1
 if LM and ND>=LM:AB=1
 if AB or Q>=40:return 0
 ms=gen()
 if not ms:return -100000+pl
 if GP>=PC:return 0
 if pl>=128 or d<=0 and ms[0][1]==0:return ev()
 if d<0:d=0
 key=B|W<<32|K<<64|SD<<96|Q<<97;e=TT.get(key);tm=None
 if e:
  tm=e[2]
  if e[0]>=d:
   s=e[1];s-=pl if s>99872 else -pl if s<-99872 else 0
   if e[3]==1 or e[3]==2 and s>=be or e[3]==3 and s<=al:return s
 ms.sort(key=lambda z:-ok(z,tm,pl))
 a0=al;bs=-100001;bm=ms[0][:2];i=0
 for p,c,_ in ms:
  mk(p,c)
  if i==0:s=-ng(d-1,-be,-al,pl+1)
  else:
   s=-ng(d-1,-al-1,-al,pl+1)
   if al<s<be:s=-ng(d-1,-be,-al,pl+1)
  un();i+=1
  if AB:return 0
  if s>bs:bs=s;bm=(p,c)
  if s>al:al=s
  if al>=be:
   if not c and not p>>10&1:KL[pl]=[(p,0)]
   break
 TT[key]=(d,bs+(pl if bs>99872 else -pl if bs<-99872 else 0),bm,3 if bs<=a0 else 2 if bs>=be else 1)
 return bs
def choose():
 global ND,AB,LM,TT,KL
 TT={};KL=[[(-1,0)]]*130;ND=0;AB=0
 ms=gen()
 if len(ms)==1:return ms[0][2]
 nb=NB+(24-B.bit_count()-W.bit_count())*350
 order=[[p,c,0,pth]for p,c,pth in ms];best=order[0]
 for d in range(1,65):
  LM=0 if d==1 else nb
  al=-100001
  for r in order:
   mk(r[0],r[1]);r[2]=-ng(d-1,-100001,-al,1);un()
   if AB:break
   if r[2]>al:al=r[2]
  if AB:break
  order.sort(key=lambda r:-r[2]);best=order[0]
  if best[2]>=99872:break
 return best[3]
def post(p,b):
 return json.load(U.urlopen(U.Request(E+p,json.dumps(b).encode(),{"content-type":"application/json"})))
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split();B=W=K=0
  for i,ch in enumerate(ps[0]):
   if ch in "bB":B|=1<<i
   if ch in "wW":W|=1<<i
   if ch.isupper():K|=1<<i
  SD=ps[1]!="b";Q=int(ps[2]);GP=0;PC=400;UN=[]
  mv="".join(NM[s]for s in choose())
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
