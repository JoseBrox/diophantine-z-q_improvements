#!/usr/bin/env python3
"""Exact audit of Sun–Li v1 §6.3 and the new nine-contact graph.
No search or external packages. Does not verify the retained arithmetic inputs.
"""
from fractions import Fraction as F
from itertools import combinations

O=[list(map(int,r)) for r in ['01111','10110','11011','11100','10100']]
profiles=[(0,1,1,0),(0,0,1,0),(0,1,0,0),(0,0,0,1),(1,1,1,1),(1,0,1,1)]

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))%2

def rank(A):
    pivots={}
    for row in A:
        x=sum(v<<i for i,v in enumerate(row))
        while x:
            h=x.bit_length()-1
            if h not in pivots:
                pivots[h]=x
                break
            x^=pivots[h]
    return len(pivots)

def verify(O,e,B,C):
    m=len(O); n=5+2*m; j0=6+m
    pr=profiles+[(0,0,0,0)]*(2*m-1)
    s,l,t,phi=map(list,zip(*pr)); W=[[0]*n for _ in range(n)]
    def edge(i,j,b):
        W[i][j]=b
        W[j][i]=b^(s[i]&s[j])
    for i in range(1,n): edge(0,i,phi[i])
    for i in range(4): edge(i+1,5,e[i])
    for i in range(6,n): edge(5,i,1)
    for i,j in combinations(range(m),2): edge(6+i,6+j,O[i][j])
    for i,j in combinations(range(1,m),2): edge(j0+i-1,j0+j-1,O[i][j])
    for j in range(1,m): edge(6,j0+j-1,O[0][j])
    for i in range(1,m):
        for j in range(1,m): edge(6+i,j0+j-1,C[i-1][j-1])
    for i in range(4):
        for j,b in enumerate(B[i]): edge(i+1,6+j,b)
    K=[r[:] for r in W]
    for i,r in enumerate(K): r[i]=sum(r)%2
    u=[1]+[0]*4+[1]*(n-5)
    v=[0]*5+[1]*(m+1)+[0]*(m-1)
    assert all(dot(r,[1]*n)==0 for r in K)
    assert all(K[i][j]^K[j][i]==(s[i]&s[j])^(s[i] if i==j else 0)
               for i in range(n) for j in range(n))
    assert all(dot(K[i],u)^(l[i]&v[i])==l[i]^t[i] for i in range(n))
    assert all(dot(K[i],v)^(s[i]&v[i])==t[i] for i in range(n))
    assert dot([a^b for a,b in zip(s,l)],v)==1
    assert dot(s,[a^b for a,b in zip(u,v)])==0
    assert dot([a^b for a,b in zip(s,t)],u)==dot(t,v)
    assert all(sum(B[g][:m])%2==profiles[g+1][2]^e[g] for g in range(4))
    assert all(sum(B[g][m:])%2==profiles[g+1][1]^profiles[g+1][3] for g in range(4))
    assert all(sum(r[j] for r in B)%2==0 for j in range(2*m-1))
    assert all(sum(r)%2==0 for r in C)
    assert all((sum(r[j] for r in C)+O[0][j+1])%2==1 for j in range(m-1))
    assert (rank(K),rank([r+[l[i]] for i,r in enumerate(K)]))==(n-1,n)

# New exact certificate: e, four scalar rows, four cross rows.
new="""0000 100000000 010010111 110001101 000011010 1111 1001 1001 1111
0011 111110101 010100010 011011000 110001111 1100 1001 1100 1001
0101 011010000 000100111 101110010 110000101 1100 0000 0101 1001
0110 010000011 011100100 001000010 000100101 0011 1001 0101 1111
1001 011001010 010011000 100101101 101111111 1001 1100 0000 0101
1010 000111111 011000111 000100111 011011111 0110 0000 1010 1100
1100 010101010 110100100 101111011 001110101 0101 0000 0110 0011
1111 110110110 101101000 111001110 100010000 1001 0110 0011 1100"""

# Original source Lemma 6.4 numerical table, transcribed for independent audit.
old="""0000 0100010000 1011000001 1001110011 0101101011 0010011100 0111111000 0011000101 1111101000 0000010010 1010101101
0011 1000000100 0001010011 1110001101 0100010011 0001000100 0000000110 0000111100 0111000001 1010100010 1111101011
0101 0101010100 0001100110 0000111010 1101000010 1001000011 1011101001 0010110010 1011110001 0000110011 0010101111
0110 1010011110 0011111010 1011001011 1001010001 1101001110 1101101001 0110101011 0110011011 1000011001 0011001111
1001 1101011010 0110010111 0001000111 1110011100 1000101111 1101101010 0101001111 0100100000 0001110001 0001110010
1010 1001100111 0011101000 1101001101 1111110110 1010111010 1101001101 1101010110 0010100101 0110111010 0110110101
1100 1101000100 1000001000 1111101101 1000011001 1010110000 1110000010 1001110101 0011110011 0001101111 1101011100
1111 1111000101 0100100011 1101101111 0000011000 0111001011 0000001001 1001100010 0111111101 0011010100 1100100111"""

def main():
    for row in new.splitlines():
        e,*rows=row.split()
        verify(O,list(map(int,e)),[list(map(int,r)) for r in rows[:4]],
               [list(map(int,r)) for r in rows[4:]])
    OO=[r+[0]*6 for r in O]+[[0]*5+r+[0] for r in O]+[[0]*11]
    for row in old.splitlines():
        e,*rows=row.split(); ev=list(map(int,e))
        b0=['011101001','011000111','001011000','001110110'] if e[-1]=='0' else ['011010000','000001101','111101110','100100011']
        B=[]
        for i,r in enumerate(b0):
            v=list(map(int,r)); v[4]^=ev[i] if i<3 else 0
            B.append(v[:5]+[0]*6+v[5:]+[0]*6)
        verify(OO,ev,B,[list(map(int,r)) for r in rows])
    T=[F(0),F(-1,2),F(-1),F(1,2399),F(-32,407)]
    for i,j in combinations(range(5),2):
        d=T[i]-T[j]
        a,b=abs(d.numerator),d.denominator
        v7=0
        for p in (2,3,5,7,11,37,2399):
            while a%p==0:
                a//=p
                if p==7: v7+=1
            while b%p==0:
                b//=p
                if p==7: v7-=1
        assert (a,b)==(1,1)
        assert O[i][j]==1^(v7%2)
    ratios={a/b for a in T if a for b in T if b}
    assert max(ratios)<16 and max(map(abs,ratios))<=2399
    # Polynomial identities checked as degree <=2 polynomials at 3 distinct points.
    for y in (F(0),F(1),F(-1)):
        a=21952*y*y+307950*y+1080001
        b=2401+343*y
        assert a==1+F(64,343)*(b-1)*(b+F(343,32))
        assert a-1==2*(32*y+225)*(343*y+2400)
        assert a+1==2*(y+7)*(10976*y+77143)
    for b in (F(0),F(1),F(-343,32)):
        y=(b-2401)/343
        assert (21952*y*y+307950*y+1080001)**2==1
    assert F(144,73)<2 and F(24,25)<1 and F(24,13)<2
    assert F(2**22-1793*2**11,512)-11>0
    assert 2*13+13+10==49
    assert 1+14+1+1+2+1==20
    print('PASS: all eight original (26,27) and new (14,15) ranks, target equations, margins, contact bits, Pell identities and precision inequalities')

if __name__=='__main__':
    main()
