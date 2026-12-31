from connect import db

libros = db.libros

# Índice simple
libros.create_index("titulo")
# Índice compuesto
libros.create_index([("autor", 1), ("anio", -1)])
# Índice multikey (array)
libros.create_index("categorias")
libros.create_index("generos")
# Índice único y disperso (permite documentos sin 'isbn')
libros.create_index("isbn", unique=True, sparse=True)

print("Índices actuales:")
for name, info in libros.index_information().items():
    print(name, "->", info)

# Verificar plan de consulta con explain()
plan = libros.find({"autor": "Ray Bradbury"}).explain()
print("\nWinning plan:", plan["queryPlanner"]["winningPlan"]["stage"])

# Eliminar índice simple
libros.drop_index("titulo_1")
print("\nÍndices tras borrar 'titulo_1':", list(libros.index_information().keys()))
