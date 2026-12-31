t = int(input())
while(t > 0):
    s = str(input()).strip()
    tong = 0
    for i in range(len(s)):
        if (s[i] >= '0' and s[i] <= '4'):
            tong += int(s[i])
        else:                              
            tong = -1
            break
       
    if tong == 5:
        print("YES")
    else:
        print("NO")
    t -= 1
