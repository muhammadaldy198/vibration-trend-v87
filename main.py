import glob

p,*_=glob.glob('../*/*/*/*')
t,v=zip(*[z for z in zip(*eval(open(p).read()).values())if z[1]>.2]);m=len(t)//5
b=sum(v[m:2*m]);d=sum(v[-2*m:-m]);e=sum(v[-m:])
l='insufficient_data'if m<6 else'spike_recovery'if e<.85*d else'no_change'if e<1.15*b else'sustained_rise'if e>1.3*d else'step_stable'
o=t[sum(y<1.2*b/m for y in v)]if l>'r'else'null'
open(p.replace('in','out'),'w').write(f'{{"label":"{l}","onset_time":{o}}}')