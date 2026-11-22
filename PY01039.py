n = int(input())
for _ in range(n):
    s = input().strip()
    if len(set(s))==2 and len(set(s[::2]))==1 and len(set(s[1::2]))==1:
        print("YES")
    else:
        print("NO")