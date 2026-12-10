from bisect import*
import os
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
t=next(a);o=[]
for _ in[0]*t:
 d=[]
 for _ in[0]*next(a):
  x=next(a);j=bisect_left(d,x)
  try:d[j]=x
  except:d.append(x)
 o+=str(len(d)),
os.makedirs('/output',exist_ok=1)
open('/output/'+f[:-2]+'out','w').write('\n'.join(o)+'\n')
