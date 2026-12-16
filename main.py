def f(s):
 t=iter(s.split());o=[]
 for _ in[0]*int(next(t,0)):
  r=int(next(t));c=int(next(t))+1;g='#'*c+'#'.join(next(t)for _ in[0]*r)+'#'*c;d={g.find('S'):0};q=[*d]
  for x in q:
   for y in x-1,x+1,x-c,x+c:
    if y not in d and g[y]!='#':d[y]=d[x]+1;q+=y,
  o+=str(d.get(g.find('E'),-1)),
 return'\n'.join(o)
import glob
a=glob.glob('/input/*.in')
for n in a:open('/output/'+n[7:-3]+'.out','w').write(f(open(n).read())+'\n')
if not a:print(f(open(0).read()))