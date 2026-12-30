"""Finite checks for the conditional moment lemma. Standard library only."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))

def count(upper, modulus, residue):
    # Number of r in [1,upper) with r == residue (mod modulus).
    first = residue % modulus
    if first == 0:
        first = modulus
    return max(0, (upper - 1 - first)//modulus + 1)

assert -F(1,16) + 7*F(1,16)**2 == -F(9,256) <= -F(1,32)
assert 8*F(1,16) + 28*F(1,16)**2 == F(39,64) <= 1
print('Exact contraction constants: -9/256 <= -1/32; 39/64 <= 1')
total = 0
for M in range(2,7):
    D = lcm(*range(1,M+1))**2
    ps = [p for p in range(M**4+1,M**5+1) if prime(p)]
    ps = sorted(set([ps[0],ps[-1]]))
    h = sum((F(1,m) for m in range(1,M+1)),F(0))
    S = sum((F(min(m,l),lcm(m,l)**2) for m in range(1,M+1) for l in range(1,M+1)),F(0))
    assert S <= 6*h
    ranges=[]
    for p in ps:
        lo,hi,second = F(100),F(0),F(0)
        for s in range(D):
            mu = F(sum(count(p*m,m*m,s) for m in range(1,M+1)),p*p)
            nu = F(sum(count(p*min(m,l),lcm(m,l)**2,s) for m in range(1,M+1) for l in range(1,M+1)),p*p)
            lam=h/p
            assert abs(mu-lam) <= F(M,p*p)
            assert lam/2 <= mu <= 2*lam
            assert nu <= S/p+F(M*M,p*p) <= 7*lam
            lo=min(lo,mu/lam);hi=max(hi,mu/lam);second=max(second,nu/lam)
            total += 1
        ranges.append((p,float(lo),float(hi),float(second)))
    print('M,D, conditional ratio ranges:',M,D,ranges)
print('Exact conditional moment cases:',total)

crt_cases=0
for M in (2,3):
    D=lcm(*range(1,M+1))**2
    p=next(p for p in range(M**4+1,M**5+1) if prime(p))
    inv=pow(D,-1,p*p)
    for s in range(D):
        for r in range(p*p):
            n=s+D*((r-s)*inv % (p*p))
            for m in range(1,M+1):
                direct=0 < n % ((p*m)**2) < p*m
                reduced=1 <= r < p*m and (r-s) % (m*m)==0
                assert direct==reduced
                crt_cases+=1
print('Exact CRT indicator comparisons:',crt_cases)
print('PASS. These finite checks supplement, and do not prove, the asymptotic theorem.')
