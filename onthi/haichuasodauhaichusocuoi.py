t = int(input())
while(t>0):
    n = input().strip()
    s = str(n)
    for i in range(len(s)):
        sodau = s[0]+s[1]
        socuoi = s[-1]+s[-2]
    if sodau == socuoi:
        print("YES")
    else:
        print("NO")

    t-=1