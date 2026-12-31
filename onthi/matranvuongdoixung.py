def matran(n,a):
    giatricheo = a[0][0]
    for i in range(n):
        if a[i][i]!=giatricheo:
            return False
        for j in range(i+1,n):
            if a[i][j]!=a[j][i]:
                return False
    return True
n = int(input().strip())
a = []
for _ in range(n):
    hang = list(map(int,input().split()))
    a.append(hang)

if matran(n,a):
    print("YES")
else:
    print("NO")