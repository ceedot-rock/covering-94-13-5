"""Build the blocks from the selected projective points and verify every five-set."""
from optimize import points, root
from itertools import combinations
from math import comb
from hashlib import sha256
import json
import numpy as np

def build(selection):
    pts=points()
    assert len(selection)==len(set(selection))==94
    assert min(selection)>=0 and max(selection)<len(pts)
    sections=(pts@pts[selection].T)%5==0
    blocks=set()
    bases={}
    for row in sections:
        labels=np.flatnonzero(row)+1
        n=len(labels)
        if n<5:
            continue
        if n<=13:
            labels=np.concatenate([labels,(np.flatnonzero(~row)+1)[:13-n]])
            blocks.add(bytes(sorted(labels.tolist())))
        else:
            if n not in bases:
                bases[n]=np.frombuffer((root/f'{n}.bin').read_bytes(),dtype=np.uint8).reshape(-1,13)
                assert bases[n].min()>=1 and bases[n].max()<=n
            mapped=labels[bases[n]-1].astype(np.uint8)
            blocks.update(r.tobytes() for r in mapped)
    print('section sizes',np.bincount(sections.sum(1)).tolist())
    return b''.join(sorted(blocks))

def verify(data):
    b=np.frombuffer(data,dtype=np.uint8).reshape(-1,13)
    assert b.min()>=1 and b.max()<=94 and np.all(b[:,1:]>b[:,:-1])
    assert len(b)*100<=125236*92
    seen=np.zeros(comb(94,5),dtype=bool)
    idx=np.array(list(combinations(range(13),5))).T
    tab=np.array([[comb(i,k) for i in range(94)] for k in range(1,6)],dtype=np.int32)
    for i in range(0,len(b),256):
        part=b[i:i+256]-1
        seen[sum(tab[j,part[:,idx[j]]] for j in range(5))]=True
    print('blocks',len(b),'covered',int(seen.sum()),'missing',int((~seen).sum()))
    assert seen.all()
    print('sha256',sha256(data).hexdigest())

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    data=build(json.loads((root/'selection-94.json').read_text()))
    verify(data)
    path=root/'94-13-5-pg.bin'
    if path.exists():assert path.read_bytes()==data
    else:path.write_bytes(data)
