import math
n = int(input())
tong = 0
while(n):
    a = int(input())
    while a%2==0:
        tong+=2
        a//=2
    i=3
    while i*i<=a:
        while a%i==0:
            tong+=i
            a//=i
        i+=2
    if a>1:
        tong+=a
    n-=1
print(tong)
