"""Find all zero- and two-to-one reductions until none remain."""
from counts import *
import sys

def mask(values):
    return sum(1<<int(x) for x in set(values))
def required(row,ids,counts):
    private=counts[ids]==1
    if not private.any():return 0
    return mask(row[idx[:,private]].ravel())

def optimize(rows,counts):
    step=0
    while True:
        step+=1
        active=np.ones(len(rows),dtype=bool)
        candidates=[]
        for start in range(0,len(rows),256):
            batch=rank(rows[start:start+256])
            private=counts[batch]==1
            # A block with a private five-set through every point must be kept intact.
            forced=np.ones(len(batch),dtype=bool)
            for j in range(13):
                forced &= private[:,(idx==j).any(axis=0)].any(axis=1)
            for j in np.flatnonzero(~forced):
                i=start+j
                need=required(rows[i],batch[j],counts)
                if not need:
                    counts[batch[j]]-=1
                    active[i]=False
                elif need.bit_count()<13:
                    candidates.append((need.bit_count(),int(i),need,mask(rows[i])))
        print('pass',step,'deleted',int((~active).sum()),'flexible',len(candidates),flush=True)
        candidates.sort(reverse=True)
        merges=0
        for pos,(_,i,need,full) in enumerate(candidates):
            if not active[i]:continue
            left=rank(rows[i:i+1])[0]
            need=required(rows[i],left,counts)
            if need.bit_count()==13:continue
            for _,j,other,full2 in candidates[pos+1:]:
                if not active[j] or (need|other).bit_count()>13:continue
                right=rank(rows[j:j+1])[0]
                union=need|required(rows[j],right,counts)
                if union.bit_count()>13:continue
                if (full&full2).bit_count()>=5:
                    # Shared five-sets that lose both copies must also survive.
                    counts[left]-=1
                    union |= required(rows[j],right,counts)
                    counts[left]+=1
                if union.bit_count()>13:continue
                pts=[x for x in range(1,95) if (union>>x)&1]
                pts+= [x for x in range(1,95) if not (union>>x)&1][:13-len(pts)]
                counts[left]-=1
                counts[right]-=1
                rows[i]=sorted(pts)
                counts[rank(rows[i:i+1])[0]]+=1
                active[j]=False
                merges+=1
                break
        print('merged',merges,'remaining',active.sum(),flush=True)
        assert counts.min()>0
        if active.all():break
        rows=rows[active]
    return b''.join(sorted(row.tobytes() for row in rows))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    if '--cache' in sys.argv:
        with np.load(root/'work.npz') as cache:
            rows,counts=cache['rows'],cache['counts']
    else:rows,counts=start()
    data=optimize(rows,counts)
    verify(data)
    out=root/'best.bin'
    if out.exists():assert data==out.read_bytes()
    else:out.write_bytes(data)
