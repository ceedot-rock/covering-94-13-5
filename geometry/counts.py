from check import build, root, verify
import json
from itertools import combinations
from math import comb
import numpy as np
from pathlib import Path
total=comb(94,5)
weights=np.array([[comb(94-x,k) for x in range(95)] for k in (5,4,3,2,1)],dtype=np.int32)
idx=np.array(list(combinations(range(13),5))).T
def rank(b):
    return total-1-sum(weights[j,b[:,cols]] for j,cols in enumerate(idx))
def start():
    best=min((json.loads(f.read_text()) for f in root.glob('trial-*.json')),key=lambda x:x['final'])
    data=build(best['points'])
    rows=np.frombuffer(data,dtype=np.uint8).reshape(-1,13).copy()
    print('seed',best['seed'],'blocks',len(rows),flush=True)
    counts=np.zeros(total,dtype=np.int16)
    for i in range(0,len(rows),256):
        ids=rank(rows[i:i+256])
        for col in ids:
            counts[col]+=1
    assert counts.min()>0 and counts.sum()==len(rows)*1287
    return rows,counts
if __name__=='__main__':
    rows,counts=start()
    np.savez(root/'work.npz',rows=rows,counts=counts)
