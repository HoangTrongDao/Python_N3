"""
t = int(input())
while(t):
    s = input().strip()
    n = len(s)
    trai = 0
    phai = n - 1
    while trai + 1 <n and s[trai]<s[trai+1]:
        trai+=1
    while phai - 1>=0 and s[phai]<s[phai-1]:
        phai-=1
    if n >=3 and 0<trai == phai <n-1:
        print("YES")
    else:
        print("NO")
    t-=1
"""
t = int(input())
while(t):
    s = input().strip()
    n = len(s)
    trai = 0
    phai = n-1
    while trai + 1<n and s[trai]>s[trai+1]:
        trai+=1
    while phai-1>0 and s[phai-1]<s[phai]:
        phai-=1
    if n>=3 and 0<trai == phai<n-1:
        print("YES")
    else:
        print("NO")
    t-=1