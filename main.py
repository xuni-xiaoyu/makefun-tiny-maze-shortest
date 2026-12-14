import os
f,=os.listdir('/input');a=open('/input/'+f).readlines();o='';i=1
for _ in[0]*int(a[0]):
 r,c=map(int,a[i].split());g=''.join(a[i+1:i+r+1]);i+=r+1;s=g.index('S');d={s:0};q=[s]
 for x in q:
  for y in x-1,x+1,x-c-1,x+c+1:
   if 0<=y<len(g)and g[y]>'#'and y not in d:d[y]=d[x]+1;q+=y,
 o+=str(d.get(g.index('E'),-1))+'\n'
open('/output/'+f[:-2]+'out','w').write(o)
