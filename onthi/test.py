n = input().strip()
while len(n) % 3!=0:
    n = '0'+n
res = ""    
for i in range(0,len(n),3):
    c = n[i:i+3]
    kq = int(c[0])*4 + int(c[1])*2 + int(c[2])
    res +=str(kq)

print(res)