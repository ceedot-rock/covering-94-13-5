from pathlib import Path
from itertools import combinations
from math import comb
import numpy as np

root = Path(__file__).resolve().parent
for v,k,t in [(92,7,4),(75,10,5),(81,11,5),(61,12,6),(66,13,6)]:
    data = (root/'witnesses'/f'{v}-{k}-{t}.bin').read_bytes()
    blocks = np.frombuffer(data, dtype=np.uint8).reshape(-1,k)
    assert blocks.min()>=1 and blocks.max()<=v and (blocks[:,1:]>blocks[:,:-1]).all()
    seen = np.zeros(comb(v,t),dtype=bool)
    idx = np.array(list(combinations(range(k),t))).T
    table = np.array([[comb(n,j) for n in range(v)] for j in range(1,t+1)],dtype=np.int32)
    for start in range(0,len(blocks),256):
        part=blocks[start:start+256]-1
        rank=sum(table[j,part[:,idx[j]]] for j in range(t))
        seen[rank]=True
    print(v,k,t,len(blocks),int(seen.sum()),len(seen),flush=True)
    if not seen.all():raise ValueError('Missing subsets')
