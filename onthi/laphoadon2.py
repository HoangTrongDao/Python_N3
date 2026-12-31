from datetime import datetime
class KhachHang:
    stt = 1
    BANG_GIA = {'1': 25, '2': 34, '3': 50, '4': 80}

    def __init__(self):
        self.ma = ""
        self.ten = ""
        self.phong = ""
        self.so_ngay = 0
        self.thanh_tien = 0

    def nhap(self):
        self.ma = f"KH{KhachHang.stt:02d}"
        KhachHang.stt += 1
        
        self.ten = input().strip()
        self.phong = input().strip()
        
        ngay_nhan = datetime.strptime(input().strip(), "%d/%m/%Y")
        ngay_tra = datetime.strptime(input().strip(), "%d/%m/%Y")
        dich_vu = int(input().strip())
        self.so_ngay = (ngay_tra - ngay_nhan).days + 1
        don_gia = KhachHang.BANG_GIA[self.phong[0]]
        self.thanh_tien = self.so_ngay * don_gia + dich_vu

    def __str__(self):
        return f"{self.ma} {self.ten} {self.phong} {self.so_ngay} {self.thanh_tien}"

if __name__ == "__main__":
    n = int(input().strip())
    ds = []
    for _ in range(n):
        kh = KhachHang()
        kh.nhap()
        ds.append(kh)
    # Sắp xếp giảm dần theo thành tiền
    ds.sort(key=lambda x: x.thanh_tien, reverse=True)

    for kh in ds:
        print(kh)
