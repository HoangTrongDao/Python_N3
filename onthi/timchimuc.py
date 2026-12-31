t = int(input())
a = list(map(int,input().split()))
x = int(input())
res = []
for i in range(t):
    if a[i]==x:
        res.append(str(i))
if len(res)==0:
    print(-1)
else:
    print(", ".join(res))