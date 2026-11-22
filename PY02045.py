s = (input()).strip()
while(len(s)>1):
    mid = len(s)//2
    dau = int(s[:mid])
    cuoi = int(s[mid:])
    tong = dau + cuoi
    s = str(tong)
    print(s)