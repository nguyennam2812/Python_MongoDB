from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client['LibraryDB']
collection = db['Books']

# them du lieu
book1 ={"title":"Lap trinh python co ban", "author": "Nguyen Van A", "year": 2022}
collection.insert_one(book1)

# truy van du lieu ($gte, ...)
print("Sach xuat ban tu 2022 tro di: ")
for book in collection.find({"year": {"$gte": 2020}}):
    print(book)
    