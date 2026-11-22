t = int(input())
while(t):
    n,d = map(int,input().split())
    a = list(map(int,input().split()))
    d = d%n
    res = a[d:] + a[:d]
    print(*res)
    t-=1
    