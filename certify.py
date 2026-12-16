"""Verify product certificates and produce canonical explicit covering designs."""
from pathlib import Path
from itertools import combinations, product
from math import comb
from functools import cache
from hashlib import sha256
import ast, json, sys

root = Path(__file__).resolve().parent
folder = root / 'components'
output = root / 'witnesses'
output.mkdir(exist_ok=True)

def masks(n, blocks):
    by_point = [0] * n
    for idx, block in enumerate(blocks):
        for p in block:
            by_point[p-1] |= 1 << idx
    return by_point

def check(n, r, blocks):
    # For each prefix, keep precisely those block IDs containing every point so far.
    by_point = masks(n, blocks)
    def visit(start, remaining, ids):
        if not ids:
            raise ValueError(f'uncovered subset in {n}, {r}')
        if remaining == 1:
            for i in range(start, n):
                if not ids & by_point[i]:
                    raise ValueError(f'uncovered subset in {n}, {r}')
        else:
            for i in range(start, n-remaining+1):
                visit(i+1, remaining-1, ids & by_point[i])
    visit(0, r, (1 << len(blocks))-1)

def prune(n, r, blocks):
    # A block is necessary iff some r-subset has no remaining alternative.
    by_point = masks(n, blocks)
    active = (1 << len(blocks))-1
    def private(row, start, left, ids):
        if not ids:
            return True
        if left == 0:
            return False
        for i in range(start, len(row)-left+1):
            if private(row, i+1, left-1, ids & by_point[row[i]-1]):
                return True
        return False
    for idx, row in enumerate(blocks):
        others = active ^ (1 << idx)
        if not private(row, 0, r, others):
            active = others
    return [row for i,row in enumerate(blocks) if active & (1 << i)]

@cache
def base(n,w,r):
    assert 0 <= r <= w <= n
    if r == 0 or w == n:
        return [bytes(range(1,w+1))]
    if w == r:
        return list(map(bytes,combinations(range(1,n+1),r)))
    if r == 1:
        return [bytes(range(min(i,n-w)+1,min(i,n-w)+w+1)) for i in range(0,n,w)]
    name = f'{n}-{w}-{r}'
    raw = (folder / (name+'.bin')).read_bytes()
    blocks = [raw[i:i+w] for i in range(0,len(raw),w)]
    assert all(len(set(row))==len(row)==w and min(row)>=1 and max(row)<=n for row in blocks)
    if len(blocks)<5000:
        blocks = prune(n,r,blocks)
    if len(blocks)>5000:
        import numpy as np
        arr = np.array([list(row) for row in blocks], dtype=np.int32)-1
        seen = np.zeros(comb(n,r), dtype=bool)
        table = np.array([[comb(i,j) for i in range(n)] for j in range(1,r+1)])
        for sub in combinations(range(w),r):
            seen[sum(table[j,arr[:,col]] for j,col in enumerate(sub))] = True
        assert seen.all(),name
    else:
        check(n,r,blocks)
    print('checked',name,len(raw)//w,'->',len(blocks),flush=True)
    return blocks

def certify(line):
    *args,plan=line.split(maxsplit=6)
    v,k,t,old,estimated,a=map(int,args)
    if v==94:return
    name=f'{v}-{k}-{t}'
    rows=ast.literal_eval(plan)
    for i,j,b,cost in rows:
        for n,w,r in [(a,b,j),(v-a,k-b,t-i)]:
            if 1<r<w<n and not (folder/f'{n}-{w}-{r}.bin').exists():
                print('pending',name,n,w,r,flush=True)
                return
    splits=set()
    result=set()
    for i,j,b,cost in rows:
        left=base(a,b,j)
        right=[bytes(x+a for x in row) for row in base(v-a,k-b,t-i)]
        assert len(left)*len(right)<=cost
        splits.update(range(i,j+1))
        result.update(x+y for x,y in product(left,right))
    assert splits==set(range(max(0,t-v+a),min(t,a)+1))
    assert len(result)<=estimated<old
    assert all(len(row)==k and len(set(row))==k and min(row)>0 and max(row)<=v for row in result)
    data=b''.join(sorted(result))
    path=output/(name+'.bin')
    if path.exists():
        assert path.read_bytes()==data
    else:
        path.write_bytes(data)
    print('CERTIFIED',name,old,len(result),comb(v,t),sha256(data).hexdigest(),flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    for line in reversed((root/'plans.txt').read_text().splitlines()):
        certify(line)
