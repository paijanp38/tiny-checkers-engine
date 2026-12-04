import json,os,urllib.request as u
T=[-1]*128;J=T[:]
for s in range(32):
 r=s>>2;f=(s&3)*2+r%2
 for d in range(4):
  a=d//2*2-1;b=d%2*2-1;x=r+a;y=f+b
  if 8>x>=0 and 8>y>=0:T[s*4+d]=x*4+(y>>1)
  x+=a;y+=b
  if 8>x>=0 and 8>y>=0:J[s*4+d]=x*4+(y>>1)
FB,FW,FK=([sum(1<<T[s*4+d]for d in D if~T[s*4+d])for s in range(32)]for D in((2,3),(0,1),range(4)))
N=[chr(97+(i&3)*2+(i>>2&1))+str(i//4+1)for i in range(32)]
ZB=[[(r*32+s+1)*99991 for s in range(32)]for r in range(4)]
Q=[ord(c)-64 for c in'BPORBFG?CEIA@CD@EABAEIJLMQUR@@@?:@B?AEB=BJDCFFCACIGHFGIC@FGDCD@8'];MP=Q[:32];KP=Q[32:]
RP=0;PL=[]
def E(P,W,K,L,v,q):
 ma=po=mo=0;oc=P|W
 for A,Bk,sg in(P,K,1),(W,L,-1):
  m=A
  while m:
   l=m&-m;g=l.bit_length()-1;m^=l;h=(g,31-g)[sg<0]
   ma+=sg*(110+28*(Bk&l>0));po+=sg*(MP,KP)[Bk&l>0][h];f=(FB,FW,FK,FK)[(Bk&l>0)*2+(sg<0)][g];mo+=sg*(oc&f!=f)
 s=ma+po+mo+ma*(24-oc.bit_count())//96;s=3+s*(1-2*v)
 return int(s*(60-q)/40)if q>=20 else s
def PP(x):
 a,b,c=x.split();Q=[0]*4;h=0
 for i,ch in enumerate(a):
  j='bBwW'.find(ch)
  if j+1:
   Q[j//2]|=1<<i;h^=ZB[j][i]
   if j&1:Q[j//2+2]|=1<<i
 v=b!='b'
 return *Q,v,int(c),h^(1<<49)*v
def U(st,sq,kg,lo,hi,oc,th,tk,ph,M,Cp):
 a=0
 for d in range(lo,hi+1):
  l=J[sq*4+d]
  if l<0 or oc>>l&1:continue
  m=T[sq*4+d]
  if~th>>m&1:continue
  a=1;t=tk|1<<m;np=ph+N[l]*RP
  if not kg and CR>>l&1:
   M+=[st|l<<5|1024];Cp+=[t]
   if RP:PL.append(np)
  else:U(st,l,kg,lo,hi,oc^1<<m,th^1<<m,t,np,M,Cp)
 if not a and tk:
  M+=[st|sq<<5];Cp+=[tk]
  if RP:PL.append(ph)
def G(P,W,K,L,v):
 global CR
 u=(P,W)[v];e=(W,P)[v];k=K|L;o=u|e;CR=(15<<28,15)[v];f=2-2*v;M,Cp,Q,PQ=[],[],[],[];m=u
 while m:
  l=m&-m;g=l.bit_length()-1;m^=l;kg=k&l;lo,hi=(0,3)if kg else(f,f+1);U(g,g,kg,lo,hi,o^1<<g,e,0,N[g],M,Cp)
  for d in range(lo,hi+1):
   t=T[g*4+d]
   if t>=0 and~o>>t&1:
    Q+=[g|t<<5|1024*(CR>>t&1)*(not kg)]
    if RP:PQ+=[N[g]+N[t]]
 if M:return M,Cp
 if RP:PL[:]=PQ
 return Q,[0]*len(Q)
def D(P,W,K,L,v,m,c,h):
 f=m&31;t=m>>5&31;w=m>>10&1;X=K|L;u=X>>f&1;F=1<<f;A=[P,W];B1=[K,L]
 h^=ZB[v*2+u][f];p=c
 while p:
  l=p&-p;g=l.bit_length()-1;p^=l;h^=ZB[(v^1)*2+(X>>g&1)][g]
 h^=ZB[v*2+(u|w)][t];h^=1<<49
 A[v]=(A[v]^F)|1<<t;A[v^1]&=~c;B1[v]=(B1[v]&~F&~c)|(u|w)<<t;B1[v^1]&=~c
 return *A,*B1,h
TT=[0]*2**19;NN=NL=NA=BM=0;I=100001;KL=[0]*64;HI=[0]*1024;CM=[0]*2048
def S(P,W,K,L,v,q,g,d,a,b,pl,h,pm=0):
 global NN,NA,BM
 NN+=1
 if NN>=NL:NA=1;return 0
 if q>=40 or g>=400:return 0
 M,Cp=G(P,W,K,L,v);n=len(M)
 if n==0:return 1-I+pl
 if d<=0 and Cp[0]==0:return E(P,W,K,L,v,q)
 k=h^q<<56^g<<40;t=k&524287;tm=0;e=TT[t]
 if e and e[0]==k:
  tm=e[4]
  if e[1]>=d and(e[2]==1 or e[2]==2 and e[3]>=b or e[2]==3 and e[3]<=a):return e[3]
 O2=sorted(range(n),key=lambda i:(M[i]==tm,Cp[i].bit_count(),M[i]&1024,M[i]==KL[pl],M[i]==CM[pm],HI[M[i]&1023]),reverse=True)
 a0=a;be=-I;bm=M[O2[0]]
 for i,ix in enumerate(O2):
  x=M[ix];c=Cp[ix];P2,W2,K2,L2,nh=D(P,W,K,L,v,x,c,h);nq=(q+1)*(not c)
  if i==0:z=-S(P2,W2,K2,L2,v^1,nq,g+1,d-1,-b,-a,pl+1,nh,x)
  else:
   r=0
   if d>=3 and not c and not x&1024 and i>=2:r=1+(d>=5 and i>=4)+(d>=8 and i>=8)
   z=-S(P2,W2,K2,L2,v^1,nq,g+1,d-1-r,-a-1,-a,pl+1,nh,x)
   if a<z<b:z=-S(P2,W2,K2,L2,v^1,nq,g+1,d-1,-b,-a,pl+1,nh,x)
  if NA:return 0
  if z>be:be=z;bm=x
  if z>a:a=z
  if a>=b:
   if not c and not x&1024:KL[pl]=x;CM[pm]=x;HI[x&1023]+=d*d
   break
 TT[t]=(k,d,1+(be>=b)+(be<=a0)*2,be,bm)
 if pl==0:BM=bm
 return be
def R(P,W,K,L,v,q,g,b,h):
 global NN,NA,NL,RP
 RP=1;PL[:]=[];M,Cp=G(P,W,K,L,v);RP=0
 NN=NA=0;NL=b
 for d in range(32):
  S(P,W,K,L,v,q,g,d+1,-I,I,0,h)
  if NA:break
 return PL[M.index(BM)if BM in M else 0]
def Y(pos,g):
 P,W,K,L,v,q,h=PP(pos);pc=(P|W).bit_count();b=8000+2000*((pc>=8)+(pc>=16))+4000*(q>=30)-2000*(g<6)
 return R(P,W,K,L,v,q,g,b,h)
PT=lambda p,y:json.load(u.urlopen(os.environ["MAKEFUN_ENV_URL"]+p,y))
while 1:
 g=PT("/game",b'{}')
 if g["status"]=="done":break
 while g["status"]=="your_move":
  m=Y(g["position"],g["plies"])
  g=PT("/move",b'{"game":%d,"move":"%s"}'%(g["game"],m.encode()))
