import os,bisect
p=os.listdir('/input')[0]
f=open('/input/'+p)
o=open('/output/%sout'%p[:-2],'w')
next(f)
for n,l in zip(f,f):
 a=[]
 for x in map(int,l.split()):q=bisect.bisect_left(a,x);a[q:q+1]=x,
 print(len(a),file=o)
