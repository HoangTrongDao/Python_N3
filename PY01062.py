import math
def nt(n):
    if n<2:
        return False
    for i in range(2,(int(math.sqrt(n))+1)):
        if n%i==0:
            return False
    return True
t = int(input())
while(t):
    s = input().strip()
    n = len(s)
    # số là số nguyên tô
    b = []
    c = []
    for i in range(len(s)):
        if (nt(int(s[i]))):
            b.append(s[i])
        else:
            c.append(s[i])
    if nt(n) and len(b)>len(c):
        print("YES")
    else:
        print("NO")
    t-=1