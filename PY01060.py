t = int(input())
while(t):
    s = input().strip()
    n = len(s)
    tic = 1
    tong = 0
    cnt = 0
    for i in range(len(s)):
        if int(s[i])==0:
            continue
        if i%2==0:
            tic*=int(s[i])
  #          cnt+=1
        else:
            tong+=int(s[i])
  #  if cnt==0:
   #     tic = 0 
    print(f"{tic} {tong}")
    t-=1