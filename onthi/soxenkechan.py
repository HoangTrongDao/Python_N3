def dk1(s):
    n = len(s)
    if n%2==0 and n >= 4:
        return True
    return False    
def dk2(s):
    if s[0] == s[2]:
        return False
    return True
def dk3(s):
    n = len(s)
    kq = s[1]
    for i in range(1,n,2):
        if s[i]!=kq:
            return False
    return True
t = int(input())
while(t>0):
    s = input().strip()
    if dk1(s) and dk2(s) and dk3(s):
        print("YES")
    else:
        print("NO")
    t-=1