class bxh:
    def __init__(self,ten,diemso,hieuso,banthang):
        self.ten = ten
        self.diemso=diemso
        self.hieuso=hieuso
        self.banthang=banthang

    def __str__(self):
        return f"{self.ten} {self.diemso} {self.hieuso} {self.banthang}"
t = int(input())
ds = []
for _ in range(t):
    ten = input().strip()
    diemso,hieuso,banthang= map(int,input().split())

    ds.append(bxh(ten,diemso,hieuso,banthang))

ds.sort(key=lambda x: (-x.diemso,-x.hieuso,-x.banthang))
for ct in ds:
    print(ct)
