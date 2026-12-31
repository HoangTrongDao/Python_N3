import math
def hh(n):
    tong = 0
    while(n!=0):
        so = n%10
        tong +=so * so
        n//=10
    return tong
def lahh(n):
    xh = set()
    while n!=1 and n not in xh:
        xh.add(n)
        n = hh(n)
    return n==1
t = int(input())
kq = lahh(t)
if(kq == 1):
    print("YES")
else:
    print("NO")