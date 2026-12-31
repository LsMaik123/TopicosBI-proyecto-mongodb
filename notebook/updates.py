from pymongo import UpdateOne
from connect import db

libros = db.libros

# update_one: aumentar stock en 1
res = libros.update_one({"titulo": "Don Quijote"}, {"$inc": {"stock": 1}})
print("update_one:", res.matched_count, res.modified_count)

# update_many: agregar campo 'disponible' a todos
res2 = libros.update_many({}, {"$set": {"disponible": True}})
print("update_many:", res2.matched_count, res2.modified_count)

# replace_one: reemplazar documento completo (cuidado con _id)
nuevo = {
    "titulo": "Don Quijote — edición nueva",
    "autor": "Cervantes",
    "anio": 1605,
    "categorias": ["clásico"],
    "stock": 3,
}
res3 = libros.replace_one({"titulo": "Don Quijote"}, nuevo)
print("replace_one:", res3.matched_count, res3.modified_count)

# Bulk write
operations = [
    UpdateOne({"titulo": "1984"}, {"$set": {"stock": 5}}),
]
res4 = libros.bulk_write(operations)
print("bulk_write modified:", res4.modified_count)
