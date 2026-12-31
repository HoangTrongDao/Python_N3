t = int(input())
for _ in range(t):
    kq = True
    n = input().strip()
    for i in range(len(n)):
        if n[i]<'0' or n[i]>'4':
            kq = False
            break
    if kq:
        print("YES")
    else:
        print("NO")