"""Optimize a 94-point restriction of PG(5,7) by point exchanges."""
from itertools import product
from pathlib import Path
import numpy as np
import json,sys

root=Path(__file__).resolve().parent
def points():
    return np.array([[0]*i+[1]+list(tail) for i in range(6)
                     for tail in product(range(7),repeat=5-i)],dtype=np.int16)

def optimize(seed):
    rng=np.random.default_rng(seed)
    pts=points()
    incident=np.empty((len(pts),2801),dtype=np.int32)
    for i in range(0,len(pts),128):
        chunk=pts[i:i+128]
        incident[i:i+128]=np.nonzero((chunk@pts.T)%7==0)[1].reshape(len(chunk),-1)
    cost=np.array([0]*5+[1]*9+[(root/f'{i}.bin').stat().st_size//13 for i in range(14,41)]+[10**6]*55)
    chosen=rng.choice(len(pts),94,replace=False)
    counts=np.bincount(incident[chosen].ravel(),minlength=len(pts)).astype(np.int32)
    score=cost[counts].sum()
    best=score+1
    for step in range(5000):
        if score<best:
            best=score
            print(step,best,counts.min(),counts.max(),flush=True)
            (root/f'q7-{seed}.json').write_text(json.dumps(sorted(chosen.tolist())))
        idx=rng.integers(94)
        old=chosen[idx]
        counts[incident[old]]-=1
        delta=cost[counts+1]-cost[counts]
        cand=rng.integers(len(pts),size=80)
        gains=delta[incident[cand]].sum(1)
        gains[np.isin(cand,chosen)]=10**8
        i=gains.argmin()
        diff=gains[i]-delta[incident[old]].sum()
        temp=45*(1-(step%1250)/1250)**2
        if diff<=0 or rng.random()<np.exp(-diff/max(temp,0.01)):
            chosen[idx]=cand[i]
            score+=diff
        counts[incident[chosen[idx]]]+=1
    assert score==cost[counts].sum()
if __name__=='__main__':optimize(int(sys.argv[1]))
