"""""
n = input()
s = str(n)
cnt3 = 0
cnt5 = 0
for i in range(len(s)):
    if(s[i]=='3'):
        cnt3+=1
    elif(s[i]=='5'):
        cnt5+=1
if cnt3 + cnt5 == 3 or cnt3 + cnt5 == 5:
    print("YES")
else:
    print("NO")
"""
n = input().strip()
cnt = n.count('3') + n.count('5')
if cnt == 3 or cnt == 5:
    print("YES")
else:
    print("NO")