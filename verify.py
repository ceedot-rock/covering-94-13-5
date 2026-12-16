"""Construct C(94,13,5) and independently mark every covered five-set."""
from pathlib import Path
from itertools import combinations, product
from math import comb
import json, hashlib
import numpy as np

root = Path(__file__).resolve().parent
def build():
    bases = [[[]], [[i, min(i+1,47)] for i in range(1,47,2)] + [[1,47]]]
    for k,t in [(5,2),(8,3),(11,4),(13,5)]:
        bases.append(json.loads((root/f'base-{k}-{t}.json').read_text()))
    blocks = set()
    for left,right in zip(bases, reversed(bases)):
        for a,b in product(left,right):
            block = bytes(sorted(a+[x+47 for x in b]))
            assert len(set(block)) == len(block) == 13 and 1 <= min(block) <= max(block) <= 94
            blocks.add(block)
    return b''.join(sorted(blocks))

def verify(data):
    blocks = np.frombuffer(data,dtype=np.uint8).reshape(-1,13)
    assert blocks.min() >= 1 and blocks.max() <= 94
    assert np.all(blocks[:,1:] > blocks[:,:-1])
    # Colexicographic rank is a bijection from five-sets to [0, C(94,5)).
    seen = np.zeros(comb(94,5),dtype=bool)
    idx = np.array(list(combinations(range(13),5))).T
    table = np.array([[comb(n,j) for n in range(94)] for j in range(1,6)],dtype=np.int32)
    for i in range(0,len(blocks),512):
        batch = blocks[i:i+512]-1
        rank = sum(table[j,batch[:,idx[j]]] for j in range(5))
        seen[rank] = True
    print('blocks',len(blocks),'covered',int(seen.sum()),'required',len(seen),'missing',int((~seen).sum()))
    assert seen.all() and len(blocks) < 129337
    print('sha256',hashlib.sha256(data).hexdigest())

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so all checks are enabled')
    data = (root/'94-13-5.bin').read_bytes()
    assert len(data) == 125236 * 13
    assert hashlib.sha256(data).hexdigest() == '2dda8c9b525166225c3380e837c88d2f6464565d8d66f52b681909dafcfb430a'
    assert data == build(), 'Construction differs from the published file'
    verify(data)
