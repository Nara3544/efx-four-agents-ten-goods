from bonus import formulas
import sys, gzip, shutil
k=int(sys.argv[1]); old=list(formulas(k))
print(max(abs(lit) for c in old for lit in c),len(old))
for c in old: print(*c,0)
sys.stdout.flush()
with gzip.open(f'bonus{k}.drup.gz','rb') as f:
 shutil.copyfileobj(f,sys.stdout.buffer)

