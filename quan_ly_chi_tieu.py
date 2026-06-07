from pymongo import MongoClient

# Ket noi monggo db
client = MongoClient('mongodb://localhost:27017/')
db = client ['QuanLyChiTieu']
collection = db ['khoan_chi']

def them_khoan_chi():
    ten = input ("Nhap ten mon hang:")
    tien = float (input("Nhap so tien: "))

    # Luu vao mongoDB
    collection.insert_one({"ten": ten, "tien": tien})
    print("Da ghi lai")

def xem_tong_chi():
    tong = 0
    for khoan in collection.find():
        print(f"{khoan['ten']}: {khoan['tien']} dong")
        tong += khoan['tien']
    print(f"---------")
    print(f"Tong cong so tien da tieu: {tong } dong")

# Menu dieu khien
while True:
    print("\n1. Them khoan chi | 2. Xem tong chi | 3. Thoat")
    chon = input ("Chon chuc nang: ")
    if chon ==  '1':
        them_khoan_chi()
    elif chon == '2':
        xem_tong_chi()
    elif chon == '3':
        break
    else:
        print("Chon sai roi, thu lai nhe")