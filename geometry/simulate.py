"""Independent annealing trials followed by steepest one-exchange descent."""
from optimize import points, root
from concurrent.futures import ProcessPoolExecutor
from threadpoolctl import threadpool_limits
import numpy as np
import json

def trial(seed):
    with threadpool_limits(limits=1):
        rng=np.random.default_rng(seed)
        pts=points()
        M=(pts@pts.T)%5==0
        incidence=np.nonzero(M)[1].reshape(len(pts),-1).astype(np.int32)
        cost=np.array([0]*5+[1]*9+[(root/f'{i}.bin').stat().st_size//13 for i in range(14,41)]+[10**6]*55,dtype=np.int32)
        chosen=rng.choice(len(pts),94,replace=False)
        occupied=np.zeros(len(pts),dtype=bool)
        occupied[chosen]=True
        counts=M[chosen].sum(0).astype(np.int32)
        score=int(cost[counts].sum())
        initial=score
        best=score
        saved=chosen.copy()
        for step in range(12000):
            idx=rng.integers(94)
            old=chosen[idx]
            counts[incidence[old]]-=1
            delta=cost[counts+1]-cost[counts]
            cand=rng.integers(len(pts),size=12)
            gains=delta[incidence[cand]].sum(1)
            gains[occupied[cand]]=10**8
            i=gains.argmin()
            diff=int(gains[i]-delta[incidence[old]].sum())
            temp=(40+20*(seed%4))*(1-(step%3000)/3000)**2
            if diff<=0 or rng.random()<np.exp(-diff/max(temp,0.01)):
                occupied[old]=False
                chosen[idx]=cand[i]
                occupied[cand[i]]=True
                score+=diff
                if score<best:
                    saved=chosen.copy()
                    best=score
            counts[incidence[chosen[idx]]]+=1
        assert score==cost[counts].sum()
        matrix=M.astype(np.float32)
        chosen=saved
        steps=0
        while True:
            counts=M[chosen].sum(0).astype(np.int32)
            after=counts-M[chosen]
            delta=cost[after+1]-cost[after]
            assert abs(delta).max()<10000
            change=np.rint(delta.astype(np.float32)@matrix.T).astype(np.int32)
            change-=change[np.arange(94),chosen,None]
            change[:,chosen]=10**8
            idx,new=np.unravel_index(change.argmin(),change.shape)
            if change[idx,new]>=0:break
            chosen[idx]=new
            steps+=1
        return dict(seed=seed,initial=initial,annealed=best,swaps=steps,final=int(cost[counts].sum()),best_remaining_change=int(change.min()),points=sorted(chosen.tolist()))

if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=4) as pool:
        for result in pool.map(trial,range(64)):
            (root/f"trial-{result['seed']}.json").write_text(json.dumps(result))
            print({k:v for k,v in result.items() if k!='points'},flush=True)
