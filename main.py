import glob
p=glob.glob('/input/*')[0];t=open(p).read().split()[1:];a=''
while t:
 r,c,*t=t;r=int(r);w=int(c)+1;g='#'.join(t[:r])+w*'#';t=t[r:];v=q={g.find('S')};e=g.find('E');d=0
 while q and e not in q:d+=1;q={x+o for x in q for o in(-w,w,-1,1)if g[x+o]!='#'}-v;v|=q
 a+=f'{d*(e in q)or-1}\n'
open(f'/output/{p[7:-2]}out','w').write(a)