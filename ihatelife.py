# cau 1
class SinhVien:
    def __init__(self, ma_sv, ho_ten, diem_tb, nganh):
        self.ma_sv = str(ma_sv)
        self.ho_ten = str(ho_ten)
        self.diem_tb = float(diem_tb)
        self.nganh = str(nganh)
    def hien_thi(self):
        print(f"MSSV:{self.ma_sv} \nHo va Ten:{self.ho_ten} \nDiem TB:{self.diem_tb} \nNganh:{self.nganh}")
        print("-----")


# cau 2:
print("cau 2")
danhsach = []
while True:
    try:
        svien = int(input("so luong: "))
        if svien < 5:
            print("it nhat 5 sinh vien")
            continue
        break
    except ValueError:
        print("nhap so")
    
for i in range(svien):
    print(f"nhap thong tin sinh vien so {i+1}")
    ma_sv = input(f"MSSV:")
    ho_ten = input(f"Ho va ten:")
    while True:
        try:
            diem_tb = float(input(f"Diem TB: "))
            if diem_tb < 0 or diem_tb > 10:
                raise ValueError
            break
        except:
            print("nhap so")
    nganh = input("Nganh: ")
    danhsach.append(SinhVien(ma_sv,ho_ten,diem_tb,nganh))
    
print("-----")
for sl in danhsach:
    sl.hien_thi()

# cau 3:
def tim_sinh_vien_theo_nganh(ds,nganh):
    finding = []
    for sv in ds:
        if sv.nganh == nganh:
            finding.append(sv)
    print(f"danh sach nganh{nganh}:")
    for sv in finding:
        sv.hien_thi()
print("cau 3")
tim_sinh_vien_theo_nganh(danhsach,"cntt")

# cau 4:
def sinh_vien_diem_cao(ds):
    score = []
    for sv in ds:
        if sv.diem_tb >=8:
            score.append(sv)
    print(f"danh sach cac ban tren 8")
    for sv in score:
        sv.hien_thi()

print("cau 4")
sinh_vien_diem_cao(danhsach)
tong2 = 0
for sv in danhsach:
    tong2 += sv.diem_tb
    diem_tb_svdc = tong2 / svien
print(f"diem tb tong toan bo danh sach: {diem_tb_svdc:.1f}")
print("-----")

# cau 5
print("cau 5")
danhsach.sort(key=lambda sv: sv.diem_tb, reverse=True)
print("danh sach giam dan: \n")
for sv in danhsach:
    sv.hien_thi()