import math
n = int(input())
while(n>0):
    s = input().strip()
    kq = False
    if s.endswith("668"):
        print("YES")
    else:
        print("NO")
    n-=1