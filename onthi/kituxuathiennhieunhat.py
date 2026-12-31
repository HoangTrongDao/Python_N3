t = int(input())
while(t>0):
    s = input().strip()
    ans = ""
    cnt = 0
    for c in s:
        dem = s.count(c)
        if dem>cnt:
            cnt = dem
            ans = c
    print(f"{ans}")
    t-=1