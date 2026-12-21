import glob, re
p=glob.glob('/input/*.in')[0]
open('/output/'+p.split('/')[-1][:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(p).read())))))
