from os import*;from re import*;del open
e=getenv;i=e('MAKEFUN_INPUT_DIR','/input');o=e('MAKEFUN_OUTPUT_DIR','/output')
f,=listdir(i);print(sum(map(int,findall(r'took=(\d{1,30})ms',open(i+'/'+f).read()))),file=open(o+'/'+f[:-2]+'out','w'))