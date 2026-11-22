import sys
import math

def nt(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

# Đọc toàn bộ dữ liệu đầu vào bất kể xuống dòng hay khoảng trắng
data = sys.stdin.read().split()

if data:
    n = int(data[0])
    # Lấy đúng n phần tử tiếp theo
    a = list(map(int, data[1:n+1]))
    
    # Tạo mảng B loại bỏ phần tử trùng lặp nhưng VẪN GIỮ NGUYÊN THỨ TỰ xuất hiện
    b = []
    da_co = set()
    for x in a:
        if x not in da_co:
            b.append(x)
            da_co.add(x)
            
    tong_tat_ca = sum(b)
    tong_trai = 0
    kq = False
    
    for j in range(len(b) - 1):
        tong_trai += b[j]
        tong_phai = tong_tat_ca - tong_trai
        if nt(tong_trai) and nt(tong_phai):
            print(j)
            kq = True
            break
            
    if not kq:
        print("NOT FOUND")
