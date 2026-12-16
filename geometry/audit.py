"""Independent reverse-label coverage and redundancy check on the saved file."""
from itertools import combinations
from math import comb
from pathlib import Path
import numpy as np

p=Path(__file__).resolve().parent
data=(p/'94-13-5-pg.bin').read_bytes()
rows=np.frombuffer(data,dtype=np.uint8).reshape(-1,13)
if not (np.all(rows[:,1:]>rows[:,:-1]) and rows.min()>=1 and rows.max()<=94):
    raise ValueError('invalid block')
# Lexicographic rank of x1 < ... < x5 on 1..94 equals
# C(94,5) - 1 - sum(C(94-x_i,6-i), i=1..5).
total=comb(94,5)
weights=np.array([[comb(94-x,k) for x in range(95)] for k in (5,4,3,2,1)],dtype=np.int32)
subsets=np.array(list(combinations(range(13),5)))
def ranks(start):
    b=rows[start:start+256]
    codes=np.full((len(b),len(subsets)),total-1,dtype=np.int32)
    for i,cols in enumerate(subsets.T):
        codes-=weights[i,b[:,cols]]
    return codes

counts=np.zeros(total,dtype=np.int32)
for i in range(0,len(rows),256):
    np.add.at(counts,ranks(i),1)
print('blocks',len(rows),'five-sets',total,'minimum multiplicity',counts.min(),'unique coverage',np.count_nonzero(counts==1),flush=True)
if counts.min()<1:raise ValueError('missing five-set')
redundant=[]
for i in range(0,len(rows),256):
    for j in np.flatnonzero(np.min(counts[ranks(i)],axis=1)>1):
        redundant.append(i+int(j))
print('individually removable',len(redundant),redundant[:10])

keep=np.ones(len(rows),dtype=bool)
for i in redundant:
    ids=ranks(i)[0]
    if counts[ids].min()>1:
        counts[ids]-=1
        keep[i]=False
if counts.min()<1:raise ValueError('lost coverage')
trimmed=rows[keep].tobytes()
from check import verify
verify(trimmed)
print('removed',int((~keep).sum()),'unique coverage after pruning',np.count_nonzero(counts==1))
target=p/'94-13-5-final.bin'
if target.exists():
    if target.read_bytes()!=trimmed:raise ValueError('file mismatch')
else:target.write_bytes(trimmed)
