class CuaRo:
    def __init__(self):
        self.ma = ""
        self.ten = ""
        self.don_vi = ""
        self.thoi_gian_gio = 0.0
        self.van_toc = 0

    def nhap(self):
        self.ten = input().strip()
        self.don_vi = input().strip()
        thoi_diem = input().strip()

        # Tạo mã: chữ cái đầu của từng từ trong đơn vị + từng từ trong họ tên (viết hoa)
        ma_dv = "".join(w[0].upper() for w in self.don_vi.split())
        ma_ten = "".join(w[0].upper() for w in self.ten.split())
        self.ma = ma_dv + ma_ten

        # Tính thời gian đua (giờ) từ mốc 6:00
        gio, phut = map(int, thoi_diem.split(":"))
        self.thoi_gian_gio = (gio - 6) + phut / 60.0

        # Tính vận tốc trung bình và làm tròn chuẩn (nửa lên: +0.5 rồi ép kiểu int)
        vt_thuc = 120.0 / self.thoi_gian_gio
        self.van_toc = int(vt_thuc + 0.5)

    def __str__(self):
        return f"{self.ma} {self.ten} {self.don_vi} {self.van_toc} Km/h"

if __name__ == "__main__":
    n = int(input().strip())
    ds = []
    for _ in range(n):
        cr = CuaRo()
        cr.nhap()
        ds.append(cr)

    # Thành tích tốt hơn (thời gian đua ít hơn / về đích sớm hơn) xếp trước
    ds.sort(key=lambda x: x.thoi_gian_gio)

    for cr in ds:
        print(cr)

