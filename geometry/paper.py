from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import json, hashlib, statistics
root=Path(__file__).resolve().parent
data=(root/'best.bin').read_bytes()
digest=hashlib.sha256(data).hexdigest()
assert digest=='f9255be9b113dab26cbbd9d7d5e383da498820abf1694e9c0a8f673215d34f51'
assert len(set(data[i:i+13] for i in range(0,len(data),13)))==len(data)//13==108116
runs=[json.loads(f.read_text()) for f in root.glob('trial-*.json')]
assert len(runs)==64 and sum(r['final'] for r in runs)==6969608
for font,file in [('Body','cambria.ttc'),('Bold','cambriab.ttf'),('Sans','segoeui.ttf'),('Label','segoeuib.ttf')]:
    pdfmetrics.registerFont(TTFont(font,'C:/Windows/Fonts/'+file))
title='A 108,116-block covering for C(94, 13, 5)'
c=Canvas(str(root/'Ptaszenski-108116.pdf'),pagesize=(612,792))
c.setAuthor('Corey R. Ptaszenski')
c.setTitle(title)
ink='#182D40'
accent='#00685E'
def put(x,y,s,font='Body',size=11.5,color=ink,right=False):
    width=pdfmetrics.stringWidth(s,font,size)
    assert (x-width>=48 if right else x+width<=564), (s,width)
    c.setFillColor(HexColor(color))
    c.setFont(font,size)
    (c.drawRightString if right else c.drawString)(x,y,s)
def start(n):
    global y
    put(54,751,'SLID PHI LABS     /     COMBINATORICS','Label',9,accent)
    put(558,751,'PREPRINT     ·     16 DECEMBER 2026','Sans',9,accent,True)
    c.setStrokeColor(HexColor('#93B1B2'))
    for h in (739,49):c.line(54,h,558,h)
    put(54,31,'Corey R. Ptaszenski     /     Covering designs','Sans',9)
    put(558,31,f'{n}    /    3','Label',9,accent,True)
    y=705
def para(s):
    global y
    for line in simpleSplit(s,'Body',11.5,503):
        put(54,y,line)
        y-=15.5
    y-=9
def head(s):
    global y
    y-=7
    put(54,y,s,'Bold',15,accent)
    y-=23
def end():
    print(y)
    assert y>44
    c.showPage()
def table(rows,xs):
    global y
    y-=5
    for i,row in enumerate(rows):
        if i%2==0:
            c.setFillColor(HexColor('#E7F2F0'))
            c.rect(54,y-6,504,22,fill=1,stroke=0)
        for j,col in enumerate(row):
            put(xs[j],y,col,'Label' if i==0 else 'Sans',9.5,ink,j>0)
        y-=22
    y-=8
start(1)
put(54,699,title,'Bold',25)
put(54,670,'Corey R. Ptaszenski','Label',12)
put(54,652,'Slid Phi Labs, inc','Sans',10,accent)
y=616
head('Abstract')
para('We construct 108,116 subsets of size 13 on a set of 94 points such that every five-element subset lies in at least one block. The construction restricts the hyperplanes of PG(5, 5) to 94 selected points, covers each section separately, and then removes or merges blocks. Direct enumeration confirms coverage of all 54,891,018 five-sets. The result improves our earlier 125,236-block construction by 13.67%.')
head('1    Statement and comparison')
para('Let C(v, k, t) denote the smallest number of k-element subsets of a v-element set needed to contain every t-element subset. Each chosen k-set is a block. In the present problem the points are numbered 1 through 94, each block contains 13 distinct points, and each target consists of five distinct points.')
put(54,y,'Theorem 1.    C(94, 13, 5) ≤ 108,116.','Bold',14)
y-=27
para('The proof combines a construction that guarantees initial coverage with reductions that preserve it. The accompanying file best.bin also gives a direct, independently checkable certificate of the bound.')
table([['Construction','Blocks','Blocks saved here','Reduction'],['La Jolla repository, v1.2 [1]','129,337','21,221','16.41%'],['Earlier product construction [2]','125,236','17,120','13.67%'],['This construction','108,116','—','—']],[62,315,453,550])
para('Each percentage uses the corresponding earlier count as its denominator. The two comparisons are against dated sources. They do not establish priority over all other constructions.')
head('What the bound leaves open')
para('A point must belong to enough blocks to cover all targets containing it. Counting these incidences gives C(v, k, t) ≥ ⌈v C(v − 1, k − 1, t − 1) / k⌉. Starting with C(90, 9, 1) = 10, successive ceilings give 91, 762, 5,906 and 42,705. This elementary lower bound leaves a large gap. The exact minimum remains undetermined by this work.')
end()
start(2)
head('2    Inducing a covering from finite geometry')
para('Use the six-dimensional vector space over the field of integers modulo 5. Identify nonzero vectors that differ by a nonzero scalar, choosing the representative whose first nonzero coordinate is 1. This gives (5⁶ − 1) / 4 = 3,906 projective points. The same normalization gives 3,906 hyperplane normals. A point x belongs to the hyperplane with normal a exactly when a · x = 0 modulo 5.')
para('Select 94 distinct projective points and label them in increasing order of their saved indices. A section is the intersection of the selected points with one hyperplane. We apply the induced covering method of Gordon, Kuperberg and Patashnik [3].')
para('Lemma. Every five selected points occur together in some section. Their five vector representatives form a matrix with five rows and six columns. Its rank is at most five, so its null space contains a nonzero vector. Normalizing that vector gives a hyperplane normal perpendicular to all five representatives. This proves the lemma even when the five vectors are dependent.')
head('3    Constructing and scoring the sections')
para('Ignore sections of size below five. For sizes 5 through 13, take one block containing the section, adding the lowest unused labels until the width is 13. For each larger size n, map the local covering of n points from [1] onto the section in increasing label order. By the lemma, the union of these local coverings covers every target. The selected configuration has section sizes from 4 through 29.')
para('The score is the sum of the local block counts before any global reductions. Each of 64 seeded trials starts from a random set of 94 points. At each step, the search samples candidate replacements for one point and considers the cheapest eligible proposal. A cooling schedule sometimes accepts a cost increase. Four cycles of 3,000 steps are followed by exhaustive steepest descent over single exchanges.')
table([['Stage','Block count or score','Change from prior stage'],['Seed 18, initial sample','114,774','—'],['Best annealing state','109,208','−5,566'],['After 15 improving exchanges','108,434','−774'],['After redundant blocks removed','108,262','−172'],['After pair replacements','108,116','−146']],[62,363,549])
para('Across the 64 trials, the post-descent scores ranged from 108,434 to 109,276 and averaged 108,900.125. For seed 18, the least costly of all 94 × 3,812 = 358,328 exchanges increased the section score by one. This observation concerns the section score before the block reductions described next.')
end()
start(3)
head('4    Exact reductions and proof of coverage')
para('Call a five-set private to a block if that block alone contains it. A block with no private five-set can be deleted. We maintain the number of blocks containing each five-set and update these counts after every accepted change.')
para('For two blocks A and B, let U be the union of the points in all five-sets that would lose their last covering block if both A and B were removed. These are the private five-sets of A and B together with the five-sets covered by exactly those two blocks. One replacement is possible if and only if U has at most 13 points. Necessity follows because the replacement must contain every lost five-set. For sufficiency, pad U to 13 points and insert the resulting block.')
para('The reduction pass deleted 172 blocks and replaced 146 pairs by single blocks. Both operations preserve coverage, proving Theorem 1. A further pass found no deletion or two-to-one replacement. Only 4,286 blocks needed pair testing. For every other block its private five-sets forced all 13 points, so a replacement would reproduce that block and miss a private five-set of its partner. Larger exchanges remain possible in principle.')
head('5    Independent verification')
para('The file best.bin contains 108,116 distinct, sorted blocks, each encoded as 13 unsigned bytes with labels 1 through 94. The file has no header. For each block, enumerate its 1,287 five-sets. Convert the labels to increasing zero-based values x₁ through x₅ and sum binomial(xᵢ, i) for i = 1 through 5. This colexicographic rank indexes the five-sets bijectively from 0 through 54,891,017. Every index was marked. Zero targets were missing.')
para('Run python verify_witness.py to check the file alone, or python reduce_pairs.py to reconstruct it from the saved trials and compare every byte. The supplement includes the local designs, their credits, the selected points and the search scripts. The SHA-256 digest of best.bin is')
put(54,y,digest,'Sans',9)
y-=24
head('References and attribution')
for name,url in [
    ('[1] D. Gordon. La Jolla Coverings Repository, v1.2 (2026).','https://doi.org/10.5281/zenodo.19735294'),
    ('[2] C. R. Ptaszenski. Product constructions for covering designs, v2.0.0 (2026).','https://github.com/ceedot-rock/covering-94-13-5/releases/tag/v2.0.0'),
    ('[3] D. Gordon, G. Kuperberg and O. Patashnik. New constructions for covering designs (1995).','https://arxiv.org/abs/math/9502238')]:
    put(54,y,name,'Body',10.5)
    put(68,y-13,url,'Sans',9,accent)
    c.linkURL(url,(68,y-16,530,y-2))
    y-=34
para('Local designs were adapted from [1] under CC BY 4.0. Contributor credits appear in credits.json. OpenAI Codex assisted with the search, code, verification and writing. This preprint has not been peer reviewed.')
end()
c.save()
