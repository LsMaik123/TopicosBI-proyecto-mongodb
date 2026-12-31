from bson.objectid import ObjectId
from connect import db

libros = db.libros

print("--- Todos los libros ---")
for doc in libros.find():
    print(doc)

print("\n--- Filtro por autor ---")
for doc in libros.find({"autor": "Gabriel García Márquez"}):
    print(doc["titulo"], doc["anio"])

print("\n--- Año >= 1950 ---")
for doc in libros.find({"anio": {"$gte": 1950}}):
    print(doc["titulo"], doc["anio"])

# Buscar por ObjectId (reemplaza por un _id real de tu colección)
example_id = ObjectId("6b3683313576a54d1c24a8eb")
print(libros.find_one({"_id": example_id}))