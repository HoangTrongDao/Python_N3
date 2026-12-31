import math
t = int(input())
while(t > 0):
    tic = 1
    tong = 0
    s = input().strip()
    co_0 = False
    for i  in range (len(s)):
        so = int(s[i])
        if i % 2 != 0:
            tong += so
        else:
            if so!=0:
                tic *= so
                co_0 = True
    if tong==0:
        print("INVALID")
    else:
        print(f"{tic/tong:.6f}")
    t-=1
    