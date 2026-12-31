from connect import db

libros = db.libros

print("--- $and implícito ---")
for doc in libros.find({"autor": "Cervantes", "anio": {"$lte": 1615}}):
    print(doc["titulo"], doc["anio"])

print("\n--- $or ---")
for doc in libros.find({"$or": [{"autor": "Cervantes"}, {"anio": {"$gte": 1900}}]}):
    print(doc["titulo"], doc["anio"])

print("\n--- $not ---")
for doc in libros.find({"anio": {"$not": {"$gte": 2000}}}):
    print(doc["titulo"], doc["anio"])

print("\n--- $nor ---")
for doc in libros.find({"$nor": [{"anio": {"$lt": 1500}}, {"stock": 0}]}):
    print(doc["titulo"], doc["anio"])

print("\n--- Arrays: $all y $size (sobre 'categorias' y 'generos') ---")
for doc in libros.find({"generos": {"$all": ["ciencia ficción", "distopía"]}}):
    print("all:", doc["titulo"])

for doc in libros.find({"categorias": {"$size": 2}}):
    print("size=2:", doc["titulo"])

# $elemMatch no funciona al no tener el campo reseñas en ningún libro
# for doc in libros.find({"reseñas": {"$elemMatch": {"usuario": "juan", "puntos": {"$gte": 4}}}}):
#     print("elemMatch:", doc["titulo"])

print("\n--- Documentos embebidos (editorial.pais) ---")
for doc in libros.find({"editorial.pais": "EE.UU."}):
    print(doc["titulo"], "->", doc["editorial"]["nombre"])

print("\n--- Regex: títulos que empiezan con 'La' ---")
for doc in libros.find({"titulo": {"$regex": "^La", "$options": "i"}}):
    print(doc["titulo"])

print("\n--- Ordenamiento, skip y limit ---")
for doc in libros.find().sort("anio", -1).skip(2).limit(5):
    print(doc["titulo"], doc["anio"])

count = libros.count_documents({"anio": {"$gte": 1900}})
print("\nCantidad (anio >= 1900):", count)
