
class DN:
    def __init__(self, i, ten, lt, th):
        self.ma = f"TS0{i}"
        self.ten = ten

        self.tongdiem = (
            (lt if lt <= 10 else lt / 10) +
            (th if th <= 10 else th / 10)
        ) / 2

        if self.tongdiem >= 9.5:
            self.xeploai = "XUAT SAC"
        elif self.tongdiem >= 8:
            self.xeploai = "DAT"
        elif self.tongdiem >= 5:
            self.xeploai = "CAN NHAC"
        else:
            self.xeploai = "TRUOT"

    def __str__(self):
        return f"{self.ma} {self.ten} {round(self.tongdiem, 2):.2f} {self.xeploai}"


ds = []

for i in range(int(input())):
    ten = input().strip()
    lt = float(input())
    th = float(input())

    ds.append(DN(i + 1, ten, lt, th))

ds.sort(key=lambda x: -x.tongdiem)

for nv in ds:
    print(nv)
