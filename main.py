import json,os
m=lambda a:sorted(a)[len(a)//2]
for f in os.listdir('/input'):
 d=json.load(open('/input/'+f));T,V=d.values()
 W=[v for v in V if v>.2];X=[t for t,v in zip(T,V)if v>.2]
 n=len(W);L='insufficient_data';o=-1;s=None
 if n>=15 and X[-1]-X[0]>=14:
  B=m(W[:n//3]);E=m(W[-8:]);F=1.3 if E>1.6*B else 1.2
  for i in range(3,n-1):
   if m(W[i-3:i+1])>F*B and m(W[i+1:i+7])>1.15*B:o=i;break
  if o>=0 and n-o>=7 and X[-1]-X[o]>=14:
   P=W[o:];k=len(P);S=sorted(P);a=m(P[:k//3]);K=m(S[-4:])
   if K>1.35*E and S[-4]>1.3*E:L='spike_recovery'
   elif E>1.15*a:L='sustained_rise'
   elif E>1.15*B:L='step_stable'
   else:L='no_change'
   s=X[o]
  elif o<0:L='no_change'
 p='/output/'+f[:-3]+'.out';open(p,'w').write(json.dumps({'label':L,'onset_time':s}));os.chmod(p,420)
