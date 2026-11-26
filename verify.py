from math import gcd,lcm
def check(n):
    a=b=0
    for k in range(1,n+1):
        r=lcm(k,n)//gcd(k,n);a+=r%k;b+=r%n
    exceptional=0; repeated=0
    for d in range(1,n):
        if n%d:continue
        t=n//d
        us=[u for u in range(1,t) if gcd(u,t)==1]
        exceptional+=sum(u%d>t%d for u in us)
        if d>=2 and t%d==0 and all(d%i for i in range(2,d)):
            repeated+=len(us)
    assert 2*(b-a)==n*exceptional and 2*(b-a)>=n*repeated
    return b-a
for n in range(1,513):check(n)
assert check(15)==0 and check(35)>0 and check(4)==2
print("Both remainder sums, exact difference and repeated-prime lower bound checked for n=1..512.")
