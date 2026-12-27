"""Four exact examples for DRX-000114. Python 3.10+, standard library."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter

def check(test):
    if not test:
        raise ArithmeticError('Example failed')

def harmony():
    f=Q(324)
    for step in (Q(5,3),Q(4,3),Q(4,3),Q(4,3)):
        f*=step
    check(f/4==320)
    roots=Counter((7*x+4*y)%12 for x in range(4) for y in range(3))
    check(roots==Counter(range(12)))
    check(Counter((r+4)%12 for r in roots)==roots)
    print('Harmony   324 -> 320 Hz. The 20 sites cover all 12 roots for each quality.')

def rhythm():
    A,B=(0,1,2,4,7,8),(0,1,2,5,6,8)
    def gaps(w):return sorted((b-a)%12 for a,b in zip(w,w[1:]+w[:1]))
    def pairs(w):return [sum((i+d)%12 in w for i in w) for d in range(12)]
    def taps(w):return sum(all((i+d)%12 in w for d in (0,2,4)) for i in w)
    check(gaps(A)==gaps(B) and pairs(A)==pairs(B))
    check(all({(k+s*i)%12 for i in A}!=set(B) for k in range(12) for s in (-1,1)))
    check((taps(A),taps(B))==(1,0))
    print('Rhythm    Same gaps and pair counts. Stencil 0,2,4 gives 1 versus 0.')

def strings():
    def response(w):
        g=Q(0)
        for i in reversed(w):g=3/(6-4*i-3*g)
        return g
    def decode(g):
        w=[]
        while g:
            r=3/g
            a={2:2,1:-2}[r.numerator*pow(r.denominator,-1,3)%3]
            w.append((6-a)//4)
            g=(a-r)/3
            check(len(w)<=10)
        return tuple(w)
    check(response((1,2))==Q(6,13))
    for n in range(1,11):
        for w in product((1,2),repeat=n):check(decode(response(w))==w)
    print('String    6/13 decodes to 12. All 2,046 words of lengths 1 to 10 recovered.')

def stereo():
    L=(0,0,1,0,0)
    R=(1,2,0,0,0)
    def mix(r,d):
        return tuple(a+b for a,b in zip(L+(0,)*d,(0,)*d+r))
    check(L==L[::-1] and mix(R,0)==mix(R[::-1],0)[::-1])
    energy=[sum(v*v for v in mix(r,1)) for r in (R,R[::-1])]
    check(energy==[10,6])
    print('Stereo    A one-sample right delay separates energies 10 and 6.')

if __name__=='__main__':
    for example in (harmony,rhythm,strings,stereo): example()
