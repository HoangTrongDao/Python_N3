class GV:
    stt = 1
    BANG_MON = {'A': 'TOAN', 'B': 'LY', 'C': 'HOA'}
    BANG_UU_TIEN = {'1': 2.0, '2': 1.5, '3': 1.0, '4': 0.0}
    def __init__(self):
        self.ma = ""
        self.ten = ""
        self.xettuyen = ""
        self.diemtin = 0.0
        self.diemchuyenmon = 0.0
        self.monhoc = ""
        self.tongdiem = 0.0
    def nhap(self):
        self.ma = f"GV{GV.stt:02d}"
        GV.stt+=1
        self.ten = input().strip()
        self.xettuyen = input().strip()
        self.diemtin = float(input().strip())
        self.diemchuyenmon = float(input().strip())

        self.monhoc = GV.BANG_MON[self.xettuyen[0]]
        uu_tien = GV.BANG_UU_TIEN[self.xettuyen[1]]

        self.tongdiem = self.diemtin * 2 + self.diemchuyenmon + uu_tien


    def xeploai(self):
        if self.tongdiem>=18:
            return "TRUNG TUYEN"
        else:
            return "LOAI"
    def __str__(self):
        return f"{self.ma} {self.ten} {self.monhoc} {self.tongdiem:.1f} {self.xeploai()}"

if __name__ == "__main__":
        n = int(input().strip())
        ds = []
        for _ in range(n):
            gv = GV()
            gv.nhap()
            ds.append(gv)

        ds.sort(key=lambda x: x.tongdiem, reverse=True)

        for gv in ds:
            print(gv)

        