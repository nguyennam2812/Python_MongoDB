from pymongo import MongoClient

# Kết nối tới MongoDB đang chạy trong Docker
client = MongoClient('mongodb://localhost:27017/')
db = client['NhatKiThuCung']
collection = db['thuCung']

# tim kiem theo ten


# 
tong_so = collection.count_documents({})
print(f"ban dang co {tong_so} thu cung")

# xoa 
collection.delete_one({"ten":"meo mun"})
print("da xoa bo meo")

# tim meo mun doi tuoi thanh 4
my_query = {"ten":"meo mun"}
my_values = {"$set": {"tuoi":"4"}}
collection.update(my_query, new_values)
print("Da cap nhat tuoi moi cho meo")

danh_sach = [
    {"ten": "Cún Con", "loai": "Chó"},
    {"ten": "Vẹt Xanh", "loai": "Chim"},
    {"ten": "Cá Vàng", "loai": "Cá"}
]
collection.insert_many(danh_sach)


# them (creat)
collection.insert_one({"ten": "Meo mun", "loai": "Meo"})
print("them thanh cong")

# read
print("Danh sach thu cung:")
for pet in collection.find():
    print(pet)

# update doi ten meo 
collection.update_one({"ten": "meo mun", {"$set": {"ten": "meo muop"}})
print("\n Da doi ten meo mun thanh meo muop")

# Ghi dữ liệu vào 
collection.insert_one({"ten": ten, "loai": "Chưa biết"})

print("Đã lưu vào nhật ký thành công!")

# Xem lại danh sách 
print("Danh sách thú cưng trong sổ:")
for pet in collection.find():
    print(pet)


danh_sach = [
    {"ten": "Cún Con", "loai": "Chó"},
    {"ten": "Vẹt Xanh", "loai": "Chim"},
    {"ten": "Cá Vàng", "loai": "Cá"}
]
collection.insert_many(danh_sach)

for pet in collection.find("loai":"cho")
    print(pet)

