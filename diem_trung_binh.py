from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client['SchollDB']
collection = db["Students"]

# tinh diem trung binh hoc sinh
pipeline1 = [
    {"$project": {
        "name": 1,
        "class": 1,
        "averge_score": {"$avg": "scores"}
        }
    }
]

# Nhom theo lop va tinh diem trung binh
pipeline2 = [
    {
        "$unwind": "$scores"
    },
    {
        "$group": {
            "_id": "$class",
            "class_avg": {"$avg": "$scores"}
        }
    },
    {
        "$sort": {"class_avg": -1}
    }
]

# Thuc thi
print(" Diem trung binh tung hoc sinh")
for hs in collection.aggregate(pipeline1):
    print(f"{hs['name']}: {hs.get('average_score', 0):.2f}")

print("\n Diem trung binh theo lop")
for lop in collection.aggregate(pipeline2):
        print(f"Lop {lop['_id']}: {lop['class_avg']:.2f}")