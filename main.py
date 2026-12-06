# 4KB checkers: alpha-beta, TT, PVS + LMR.
import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
T='1:6:2221377469958<<9=@@<ABBB2221,25/285/28;58>;55;>85;82/582/52,'
A=[ord(c)-50 for c in T[:32]];A+=A[31::-1]
D=[ord(c)-50 for c in T[32:]];D+=D[31::-1]
S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a,b=(1,1,-1,-1)[d],(-1,1,-1,1)[d];x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   S[q*4+d]=x*4+(y>>1);X,Y=x+a,y+b
   if 0<=X<8 and 0<=Y<8:J[q*4+d]=X*4+(Y>>1)
V,M=175,100000
def G(B,W,K,d):
 us=(B,W)[d];th=(W,B)[d];oc=B|W;v=[];w=[];a,b=(0,2)if d==0 else(2,4);m=us
 while m:
  z=m&-m;sq=z.bit_length()-1;m^=z;kg=(K>>sq)&1;C,F=(0,4)if kg else(a,b)
  def j(c,oc,th,t,p):
   g=0
   for i in range(C,F):
    l=J[c*4+i]
    if l<0 or oc&(1<<l):continue
    e=S[c*4+i]
    if not th&(1<<e):continue
    g=1;n=t|(1<<e);k=(not kg)and(l>27 if d==0 else l<4)
    if k:v.append((sq,l,n,1,p+(l,)))
    else:j(l,oc&~(1<<e),th&~(1<<e),n,p+(l,))
   if not g and t:v.append((sq,c,t,0,p))
  j(sq,oc&~z,th,0,(sq,))
  for i in range(C,F):
   t=S[sq*4+i]
   if t<0 or oc&(1<<t):continue
   k=(not kg)and(t>27 if d==0 else t<4)
   w.append((sq,t,0,k,(sq,t)))
 return v if v else w
class C:
 def __init__(s):
  s.t={};s.n=0;s.a=0;s.z=[]
 def p(s,B,W,K,d,q):
  s.b,s.w,s.g,s.i,s.q=B,W,K,d,q;s.z=[];e=t=c=0
  for sq in range(32):
   z=1<<sq;o=B&z;w=W&z
   if o or w:
    c+=1;g=K&z;q=sq+32*(w!=0);v=(V+D[q])if g else(100+A[q])
    e+=v if o else -v;t+=v if o else -v
  s.e,s.m,s.c=e,t,c
 def f(s,mv):
  a,b,c,w,_=mv;B,W,K=s.b,s.w,s.g;s.z.append((B,W,K,s.i,s.q,s.e,s.m,s.c));u=s.i;Sg=1-u*2;fb=1<<a;tb=1<<b;kg=(K>>a)&1;t=c
  while t:
   z=t&-t;zq=z.bit_length()-1;t^=z;s.c-=1;q=zq+32*(1-u)
   o=(V+D[q])if(K>>zq)&1 else(100+A[q]);s.e+=Sg*o;s.m+=Sg*o
   if u==0:W^=z
   else:B^=z
  K&=~c
  if kg:K^=fb|tb
  elif w:K|=tb
  o1=a+32*u;o2=b+32*u
  if u==0:B^=fb|tb
  else:W^=fb|tb
  s.e+=Sg*((D[o2]if kg or w else A[o2])-(D[o1]if kg else A[o1]))
  if w and not kg:s.e+=Sg*V;s.m+=Sg*(V-100)
  s.b,s.w,s.g=B,W,K;s.q=0 if c else s.q+1;s.i=1-u
 def o(s):
  (s.b,s.w,s.g,s.i,s.q,s.e,s.m,s.c)=s.z.pop()
 def d(s,mv,y,t):
  K=s.g
  def r(m):
   c=m[2]
   return(1<<30)if m==t else(1<<29)+c.bit_count()*4+(c&K).bit_count()+(8 if m[3] else 0)if c else(1<<28)if m[3]else 0
  mv.sort(key=r,reverse=True);return mv
 def s(s,dp,al,be,y):
  s.n+=1
  if s.n>=s.N:s.a=1;return 0
  if s.q>=40:return 0
  mv=G(s.b,s.w,s.g,s.i)
  if not mv:return -M+y
  if dp<=0 and not mv[0][2]:return(s.e+int(s.m*(24-s.c)/96))*(1-s.i*2)
  ky=(s.b,s.w,s.g,s.i);en=s.t.get(ky);tm=None
  if en and en[0]>=dp:
   ed,ef,es,em=en;tm=em;z=es-y if es>M-256 else es+y if es<-M+256 else es
   if ef==1 or(ef==2 and z>=be)or(ef==3 and z<=al):return z
  mv=s.d(mv,y,tm);a0=al;bs=-M-1;bm=mv[0]
  for i,m in enumerate(mv):
   s.f(m)
   sc=-s.s(dp-1,-be,-al,y+1)if i==0 else -s.s(dp-1-(dp>=3 and i>2 and m[2]+m[3]==0),-al-1,-al,y+1)
   if i and sc>al:sc=-s.s(dp-1,-be,-al,y+1)
   s.o()
   if s.a:return 0
   if sc>bs:bs=sc;bm=m
   if sc>al:al=sc
   if al>=be:break
  z=bs+y if bs>M-256 else bs-y if bs<-M+256 else bs
  s.t[ky]=(dp,1+(bs>=be)+(bs<=a0)*2,z,bm)
  return bs
 def R(s):
  mv=G(s.b,s.w,s.g,s.i)
  if not mv:return None
  if len(mv)==1:return mv[0]
  o=list(mv);sc={};bs=o[0];s.n=0
  for d in range(1,17):
   s.a=0;al=-M-1
   for m in o:
    s.f(m);x=-s.s(d-1,-M-1,-al,1);s.o()
    if s.a:break
    sc[m]=x
    if x>al:al=x
   if s.a:break
   o.sort(key=sc.get,reverse=True);bs=o[0]
  return bs
def P(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode())
 with u.urlopen(q)as r:return json.load(r)
g=P('/game',{})
w=0
while g['status']!='done':
 c=C()
 while g['status']=='your_move':
  z=g['position'].split();B=W=K=0
  for i,ch in enumerate(z[0]):
   if ch=='.':continue
   if ch in'bB':B|=1<<i
   else:W|=1<<i
   if ch in'BW':K|=1<<i
  d=z[1]!='b';lg=g['legal_moves']
  c.N=max(3000,13000-3*w-10*g['plies']);c.p(B,W,K,d,int(z[2]));m=c.R()
  mv=''.join(chr(97+((x&3)*2+(x>>2&1)))+str(x//4+1)for x in m[4])
  if mv not in lg:mv=lg[0]
  w+=1
  g=P('/move',{'game':g['game'],'move':mv})
 g=P('/game',{})
