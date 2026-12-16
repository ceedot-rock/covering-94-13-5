from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
import ast, hashlib
p=Path(__file__).resolve().parent
pdf=Canvas(str(p/'Covering-bounds.pdf'),pagesize=(612,792))
pdf.setTitle('Product constructions for covering designs')
pdf.setAuthor('Corey R. Ptaszenski')
ink='#132E40'
teal='#09695D'
def put(x,y,s,size=11,font='Times-Roman',color=ink,right=False):
    pdf.setFont(font,size)
    pdf.setFillColor(HexColor(color))
    (pdf.drawRightString if right else pdf.drawString)(x,y,s)
def para(y,s):
    for line in simpleSplit(s,'Times-Roman',11.5,502):
        put(55,y,line,11.5)
        y-=15
    return y-9
def page(i):
    put(55,751,'SLID PHI LABS    /    DISCRETE MATHEMATICS',9,'Helvetica-Bold',teal)
    put(557,751,'PREPRINT    /    V2.0.0',9,'Helvetica',teal,True)
    pdf.setStrokeColor(HexColor('#91B8B4'))
    pdf.line(55,739,557,739)
    pdf.line(55,49,557,49)
    put(55,32,'Corey R. Ptaszenski    /    Slid Phi Labs, inc',9,'Helvetica')
    put(557,32,f'{i}   /   3',9,'Helvetica',ink,True)
def heading(y,s):
    put(55,y,s,15,'Times-Bold',teal)
def table(y,labels,rows,xs,step=21):
    for i,row in enumerate([labels]+rows):
        if i%2==0:
            pdf.setFillColor(HexColor('#E9F3F2'))
            pdf.rect(55,y-5,502,step,fill=1,stroke=0)
        for j,col in enumerate(row):
            put(xs[j],y,str(col),9.5,'Helvetica-Bold' if i==0 or j==3 else 'Helvetica',ink,j>0)
        y-=step
    return y
scores={77:175063,79:165027,86:153047,92:131122}
rows=[]
lines=(p/'plans.txt').read_text().splitlines()
for line in lines:
    *head,plan=line.split(maxsplit=6)
    v,k,t,old,new,a=map(int,head)
    f=(p if v==94 else p/'witnesses')/f'{v}-{k}-{t}.bin'
    count,rem=divmod(f.stat().st_size,k)
    assert rem==0 and count<=new
    rows.append((f'({v}, {k}, {t})',f'{old:,}',format(scores[v],',') if v in scores else '-',f'{count:,}',f'{old-count:,}',f'{100*(1-count/old):.2f}%'))
page(1)
put(55,699,'Product constructions for covering designs',25,'Times-Bold')
put(55,673,'Corey R. Ptaszenski   /   Slid Phi Labs, inc',12,'Helvetica',teal)
para(642,'We give explicit coverings for thirteen parameter triples that improve the upper bounds in the La Jolla Coverings Repository (LJCR) [1]. The largest absolute reduction is 20,044 blocks for C(77, 25, 8). This design also saves 15,884 blocks against the smaller construction reported by Numaro [2]. We use a standard product method [3], split optimization and removal of redundant component blocks.')
heading(553,'1   Results')
para(532,'C(v, k, t) is the fewest k-element blocks on v points needed to contain every t-element subset. Each row gives a constructive upper bound. Savings and percentages use the LJCR column as their baseline. A dash means that [2] reports no comparison for that row.')
table(460,['(v, k, t)','LJCR [1]','Numaro [2]','This work','Saved','Reduction'],rows,[62,206,300,388,468,549],22)
para(130,'These comparisons concern specific dated sources. They establish neither optimality nor first discovery. Separate live tables may contain smaller constructions. The public release [4] contains the 94-point case. The other results are documented in the accompanying research archive.')
pdf.showPage()
page(2)
heading(702,'2   A product bound for intervals of splits')
y=para(678,'Split the ground set into parts A and B of sizes a and v minus a. A target t-set has s points in A. Consider an interval of feasible values i through j for s. Choose a width b for A, leaving k minus b for B. On A take a family of b-sets covering all j-sets. On B take a family of (k minus b)-sets covering all (t minus i)-sets.')
y=para(y,'Form every union of one block from each family. To see why this works, extend the s points in A to a j-set and the remaining points in B to a (t minus i)-set. Each extension lies in an appropriate component block. Their union therefore contains the target. This proves coverage for every split in the interval. Taking intervals that partition the feasible splits proves coverage of the entire ground set.')
y=para(y,'For each interval, minimize the product of the two available component counts over feasible b. Start with zero cost for the empty prefix of splits. For each right endpoint j, minimize the cost of each final interval [i, j] plus the best cost through i minus one. Repeat over part sizes and retain the cheapest plan. This optimizes the specified search space only.')
heading(y-12,'3   Worked construction for C(77, 25, 8)')
y=para(y-35,'Take 38 points on the left and 39 on the right. Each row uses one split s. Widths add to 25. The last column counts unions before deduplication.')
example=[]
for i,j,b,cost in ast.literal_eval(lines[-1].split(maxsplit=6)[-1]):
    def size(n,w,r):
        if not r:return 1
        if r==1:return (n+w-1)//w
        return (p/'components'/f'{n}-{w}-{r}.bin').stat().st_size//w
    l=size(38,b,j)
    r=size(39,25-b,8-i)
    assert l*r==cost
    example.append((i,b,25-b,l,r,f'{cost:,}'))
y=table(y-12,['Split','Left width','Right width','Left count','Right count','Unions'],example,[62,177,265,352,449,549],19)
para(y-12,'The nine products sum to 159,179. Distinct left widths separate these nine families. The proof accounts for all 21,042,072,975 target eight-sets without enumerating them globally.')
pdf.showPage()
page(3)
heading(701,'4   Verification and reproducibility')
y=para(675,'For the 94-point case, the independent check ranks all five-subsets of each constructed block in colexicographic order and marks them in a Boolean array. All 54,891,018 positions were marked. The checker and binary witness are public [4]. Direct enumeration also found zero misses for the 92-, 75-, 81- (width 11), 61- and 66-point designs using crosscheck.py.')
y=para(y,'For the other twelve cases, the verifier checks component families exhaustively. It intersects block incidence masks along every increasing point prefix, or marks subset ranks for large block families. Empty sets, singletons and complete families follow directly from their constructions. It checks the split ranges, forms every Cartesian product, validates labels and widths, removes duplicates and writes the resulting sorted blocks. The proof in Section 2 then covers the original targets.')
y=para(y,'In the 48-point component with width 21 and strength 7, nine of the original 3,285 blocks could be removed. A block can be deleted when every seven-set it contains still lies in another active block. Exhaustive verification of the reduced family confirmed coverage. This lowers the 79-point count from 147,717 to 147,708. Removing 560 duplicate unions in the 80-point construction yields 150,732 distinct blocks.')
y=para(y,'For reproduction, run search.py against coverdata.json from [1], then run certify.py with the supplied components and plans.txt. Run verify.py separately for the 94-point case. Binary witnesses store one unsigned byte per point, using labels from 1 through v, with k bytes per block and no header. The accompanying manifest identifies source designs and file digests.')
heading(y-11,'5   Sources and credits')
y-=35
for label,url in [
    ('[1] D. Gordon. La Jolla Coverings Repository, v1.2 and v1.2.1 (2026). CC BY 4.0.','https://doi.org/10.5281/zenodo.24119701'),
    ('[2] Numaro AI Autoresearch Team. Covering-design records, NUMARO-2026-006 (2026).','https://numaro.tech/research/covering-designs-la-jolla-2026/'),
    ('[3] D. Gordon, G. Kuperberg and O. Patashnik. New constructions for covering designs (1995).','https://doi.org/10.1002/jcd.3180030404'),
    ('[4] C. R. Ptaszenski. A 125,236-block covering for C(94, 13, 5), v1.0.0.','https://github.com/ceedot-rock/covering-94-13-5/releases/tag/v1.0.0')]:
    put(55,y,label,10.5)
    put(70,y-15,url,9,'Helvetica',teal)
    pdf.linkURL(url,(70,y-19,540,y-4))
    y-=41
para(y-5,'The base designs are due to the contributors credited in the manifest. OpenAI Codex assisted with search, implementation, verification and drafting. This technical note has not been peer reviewed.')
pdf.save()
