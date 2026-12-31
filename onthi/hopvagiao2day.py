t = int(input())
while(t>0):
    n,m = map(int,input().split())
    a = set(map(int,input().split()))
    b = set(map(int,input().split()))
    hop = a|b
    giao = a&b
    kq = len(giao)/len(hop)
    print(f"{kq:.5f}")
    t-=1