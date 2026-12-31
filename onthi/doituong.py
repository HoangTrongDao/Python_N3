class TS:
    def __init__(self):
        self.ten = ""
        self.m1=0
        self.m2=0

    def nhap(self):
        self.ten = " ".join(input().strip().split()).title()
        self.m1,self.m2 = map(int,input().split())

    def __str__(self):
        return f"{self.ten} {self.m1} {self.m2}"

t = int(input())
ds = []
for _ in range(t):
    ts = TS()
    ts.nhap()
    ds.append(ts)

ds.sort(key = lambda x:(-x.m1,x.m2,x.ten))
for i in ds:
    print(i)    