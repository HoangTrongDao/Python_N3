t = int(input())
while(t):
    s = input().strip()
    kq = True
    for i in range(len(s)):
        if s[i]!='0' and s[i]!='1' and s[i]!='2':
            kq = False
            break
    if kq:
        print("YES")
    else:
        print("NO")
    t-=1
