from collections import Counter
s = input().strip()
# Tách từng cặp 2 chữ số và đếm tần suất ngay lập tức (vẫn giữ đúng thứ tự xuất hiện)
dem = Counter(int(s[i:i+2]) for i in range(0, len(s) - 1, 2))
#dem nguyen to
dem = Counter(x for i in range(0, len(s) - 1, 2) if (x := int(s[i:i+2])))
for so, so_lan in dem.items():
    print(so, so_lan)




## he cow cosos 8
s = input().strip()
while   len(s) %3!=0:
    s = '0' + s
res = ""
for i in range(0,len(s),3):
    cum = s [i:i+3]
    giatri = int(cum[0]) * 4 + int(cum[1]) *2 + int(cum[2])
    res +=str(giatri)
print(res)