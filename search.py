from functools import cache
import math,json,sys
D={tuple(map(int,k[2:-1].split(','))):v['size'] for k,v in json.load(open(sys.argv[1],'rb')).items()}
@cache
def f(v,k,t):
    if t==0 or k>=v:return 1
    if k==t:return math.comb(v,t)
    if t==1:return math.ceil(v/k)
    return D.get((v,k,t),10**12)
@cache
def product(a,c,k,j,h):
    return min((f(a,b,j)*f(c,k-b,h),b) for b in range(j,k-h+1))
def solve(v,k,t,a):
    c=v-a
    start=max(0,t-c)
    dp={start:(0,[])}
    for j in range(start,min(a,t)+1):
        options=[]
        for i in range(start,j+1):
            if j+t-i>k:continue
            cost,b=product(a,c,k,j,t-i)
            options.append((dp[i][0]+cost,dp[i][1]+[(i,j,b,cost)]))
        dp[j+1]=min(options)
    return dp[min(a,t)+1]
for (v,k,t),old in D.items():
    new,plan,a=min((*solve(v,k,t,a),a) for a in range(1,v//2+1))
    if new<old:print(v,k,t,old,new,a,plan,flush=True)
