from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client['SchollDB']
collection = db["Students"]

# don du lieu sach
collection.delete_many({})

#Them 3 hoc sinh
hoc_sinh_list = [
    {"name": "Nguyen Van A", "subject": "tin hoc", "diem":[8,7,9], "status": "active"},
    {"name": "Tran Thi B", "subject": "Tin hoc", "scores": [6, 8, 8], "status": "active"},
    {"name": "Le Van C", "subject": "Tin hoc", "scores": [9, 9, 10], "status": "active"}
]
collection.insert_many(hoc_sinh_list)
print("Da them 3 hoc sinh vao he  thong")

# Cap nhta diem 10 cho hoc sinh A
collection.update_one(
    {"name": "Nguyen Van A"}, 
    {"$push": {"scores": 10}}
    )
print("Da them diem 10 vao cho Nguyen Van A")

# Truy van hoc sinh co it nhat 1 diem >= 9
print("\n Danh sach hoc sinh co diem >= 9") 
query = {"scores":{"$gte": 9}}
for hs in collection.find(query):
    print(f"Hoc sinh: {hs['name']}, Diem: {hs['scores']}")

# Cap nhat trang thai hoc sinh
result = collection.update_many(
    {"status": "active"},
    {"$set": {"status": "graduated"}}
    )
print(f"\nDa chuyen trang thai cho {result.modified_count} hoc sinh sang 'gradute'.") # modified_count: so luong thuc su da thay doi (khong tinh co san), matched_count : so luong tim thay( thuc te co)