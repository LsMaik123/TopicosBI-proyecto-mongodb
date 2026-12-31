# TopicosBI-proyecto-mongodb

Proyecto educativo para aprender **MongoDB** y **MongoDB Atlas** con **Python (`pymongo`)** en **VS Code**, integrando control de versiones con **Git/GitHub** y automatización de integración continua (CI) con **Jenkins**.

El caso práctico trabaja sobre la base de datos `biblioteca27` (colecciones `libros` y `editores`) e incluye conexión, operaciones CRUD, consultas avanzadas, índices, modelado con documentos embebidos/referenciados y pipelines de agregación.

## Estructura del proyecto

```text
TopicosBI-proyecto-mongodb/
├── .env                         # Credenciales locales y de Atlas (NO se sube a GitHub)
├── .env.example                 # Plantilla de variables de entorno
├── .gitignore                   # Archivos y carpetas excluidos de Git
├── requirements.txt             # Dependencias de Python
├── README.md                    # Documentación del proyecto
├── Jenkinsfile                  # Pipeline declarativo de CI para Jenkins
├── data/
│   └── sample_data.json         # Datos de muestra (editores y libros)
├── notebook/                    # Scripts Python ejecutables
│   ├── connect.py               # Conexión a MongoDB Localhost o Atlas
│   ├── inserts.py               # Inserciones (insert_one, insert_many)
│   ├── reads.py                 # Consultas y filtros básicos
│   ├── updates.py               # Actualizaciones (update_one, update_many, replace_one, bulk_write)
│   ├── deletes.py               # Eliminaciones (delete_one, delete_many)
│   ├── advanced_queries.py      # Operadores lógicos, arrays, embebidos, regex, sort/skip/limit
│   ├── indexes_and_perf.py      # Creación/eliminación de índices y análisis con explain()
│   ├── aggregation_examples.py  # Pipelines con $group, $unwind, $lookup y $project
│   └── load_sample_data.py      # (Opcional) Carga de data/sample_data.json desde Python
└── notebooks/                   # Exploración interactiva con Jupyter
    └── tutorial_mongodb.ipynb   # Tutorial completo con pandas y gráficos en matplotlib
```

## Requisitos previos

* **Python 3.10+**
* **Git** y **Git Bash** (en Windows)
* **Visual Studio Code** (con extensiones de Python y Jupyter)
* **MongoDB Server** instalado localmente y **MongoDB Compass** (opcional si trabajas solo con Atlas)
* Cuenta en **MongoDB Atlas** con un clúster activo (por ejemplo, plan gratuito `M0`)

## Configuración paso a paso

### 1. Crear y activar el entorno virtual (`myenv`)

* **Windows (Git Bash):**
  ```bash
  python -m venv myenv
  source myenv/Scripts/activate
  ```
* **Windows (PowerShell):**
  ```powershell
  python -m venv myenv
  .\myenv\Scripts\Activate.ps1
  ```
* **Linux / macOS:**
  ```bash
  python3 -m venv myenv
  source myenv/bin/activate
  ```

### 2. Instalar dependencias

Con el entorno virtual `(myenv)` activo:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Paquetes principales utilizados: `pymongo`, `dnspython` (requerido para `mongodb+srv://`), `python-dotenv`, `pandas`, `jupyterlab`, `matplotlib`, `ipykernel` y `pytest`.

*(Si agregas o actualizas librerías, actualiza el archivo con `pip freeze > requirements.txt`.)*

### 3. Configurar variables de entorno (`.env`)

Crea un archivo `.env` en la raíz tomando como base `.env.example`:

```env
# Conexión a MongoDB Localhost
MONGODB_URI=mongodb://localhost:27017

# Conexión a MongoDB Atlas
MONGODB_URI_ATLAS=mongodb+srv://<usuario>:<db_password>@cluster0.<xxxxxxx>.mongodb.net/?retryWrites=true&w=majority

# Nombre de la base de datos
MONGODB_NAME=biblioteca27
```

**Notas para MongoDB Atlas:**
1. En **Security → Database Access**, verifica tu usuario y contraseña de base de datos.
2. En **Security → Network Access**, agrega tu dirección IP actual (**Add My Current IP Address**).
3. Si la contraseña contiene caracteres especiales (`@`, `#`, `:`, `/`, `%`), codifícalos en formato URL (por ejemplo, `@` → `%40`).
4. Asegúrate de que `.env` y `myenv/` estén listados en `.gitignore` antes de hacer `git commit`.

**Elegir entre Localhost y Atlas:** en `notebook/connect.py` deja **una sola** línea activa (`MONGODB_URI` o `MONGODB_URI_ATLAS`). MongoDB creará la base `biblioteca27` y la colección `libros` automáticamente al insertar el primer documento.

## Ejecución de los scripts (`notebook/`)

Ejecuta los archivos desde la raíz del proyecto con el entorno virtual activo y siguiendo este orden:

| Orden | Comando | Descripción |
| :---: | :--- | :--- |
| 1 | `python notebook/connect.py` | Valida la conexión (`ping`) y lista las colecciones existentes en `biblioteca27`. |
| 2 | `python notebook/inserts.py` | Inserta los 3 libros iniciales (`insert_one` + `insert_many`) y los 20 libros adicionales de la guía. |
| 3 | `python notebook/reads.py` | Ejecuta lecturas generales, filtros por autor, operadores de comparación (`$gte`) y ejemplo por `ObjectId`. |
| 4 | `python notebook/updates.py` | Ejecuta `update_one` (`$inc`), `update_many` (`$set`), `replace_one` y `bulk_write`. |
| 5 | `python notebook/advanced_queries.py` | Aplica `$and`, `$or`, `$not`, `$nor`, consultas en arrays (`$all`, `$size`, `$elemMatch`), subdocumentos (`editorial.pais`), regex, ordenamiento, `skip`/`limit` y `count_documents`. |
| 6 | `python notebook/indexes_and_perf.py` | Crea índices simple, compuesto, multikey (`categorias`, `generos`) y único/disperso (`isbn`), revisa `explain()` y elimina `titulo_1`. |
| 7 | `python notebook/aggregation_examples.py` | Ejecuta agregaciones por autor, `$unwind` de `categorias` y `generos`, y `$lookup` con `editores`. |
| 8 | `python notebook/deletes.py` | Ejecuta `delete_one` y `delete_many` (el vaciado total de la colección está comentado por seguridad). |

> **Nota sobre la colección:** ejecuta `inserts.py` una sola vez para evitar documentos duplicados. Los 3 primeros documentos usan el esquema `categorias`/`stock`, mientras que los 20 adicionales usan `generos`/`prestado`/`editorial` (y *Cien años de soledad* figura en ambos bloques tal como en la guía original). Para que el `$lookup` devuelva nombres de editorial en `editor_info`, carga la colección `editores` y el campo `editor_id`.

## Datos de muestra (`data/sample_data.json`)

Contiene documentos de ejemplo para las colecciones `editores` y `libros` vinculados mediante `editor_id`. Puedes cargarlo:

* **Desde Python:** ejecutando `python notebook/load_sample_data.py` (o la sección 2 del notebook interactivo, que sincroniza `editores` de forma idempotente).
* **Con `mongoimport`:** separando `editores` y `libros` en archivos JSON independientes con arreglos de documentos y pasando la bandera `--jsonArray`.

## Notebook interactivo (`notebooks/tutorial_mongodb.ipynb`)

1. Abre `notebooks/tutorial_mongodb.ipynb` en VS Code.
2. Selecciona el kernel de Python correspondiente a **`myenv`**.
3. Ejecuta las celdas en orden (**Run All**).

El notebook cubre: conexión reutilizando `notebook/connect.py`, inserción inicial no duplicante + demo CRUD temporal, exploración con `pandas`, agregaciones (autores, categorías, géneros, `$lookup` y distribución por década), cuatro visualizaciones con `matplotlib` e inspección de índices y plan ganador (`explain()`).

## Integración continua con Jenkins (`Jenkinsfile`)

El repositorio incluye un pipeline declarativo básico con tres etapas:

1. **Checkout:** descarga el código fuente del repositorio (`checkout scm`).
2. **Install:** crea el entorno virtual `myenv`, lo activa y ejecuta `pip install -r requirements.txt`.
3. **Run tests:** ejecuta `pytest -q || true` para validar el entorno y futuras pruebas unitarias.

*(El `Jenkinsfile` está configurado para agentes Linux/Docker usando `. myenv/bin/activate`. Si tu instancia de Jenkins corre directamente en Windows sin Bash, adapta las etapas a `bat` usando `myenv\Scripts\`.)*

## Autor

**Miguel Ángel Muñoz Chugden** — Ingeniería de Sistemas, Universidad Nacional de Cajamarca
