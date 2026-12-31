import math
def dk1(n):
    s = str(n)
    for i in range(len(s)):
        if ('0'<=s[i]) and (s[i]<='9'):
            return False
    return True
def dk2(n):
    s = str(n)
    if len(s)%2==0:
        return False
    return True
def dk3(s):
    s = s.lower()
    return s == s[::-1]
t = int(input())
for _ in range(t):
    n = input().strip()
    if dk1(n) and dk2(n) and dk3(n):
        print("YES")
    else:
        print("NO")