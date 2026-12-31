t = int(input())
for _ in range(t):
    n = int(input())
    s = 0.0
    sign = 1

    st=1 if n%2!=0 else 2

    for i in range(st,n+1,2):
        s+=sign*(1/i)
        sign = -sign

    print(f"{s:.5f}")