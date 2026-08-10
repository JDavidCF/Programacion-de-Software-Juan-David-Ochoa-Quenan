import sqlite3

DATABASE = "modulos.db"

def obtener_conexion():
    conexion = sqlite3.connect(DATABASE)
    conexion.row_factory = sqlite3.Row
    return conexion

def inicializar_db():
    with obtener_conexion() as conexion:
        cursor = conexion.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS modulos (
                id INTEGER PRIMARY KEY,
                titulo TEXT NOT NULL,
                lenguaje TEXT NOT NULL,
                horas INTEGER NOT NULL,
                disponible BOOLEAN NOT NULL
            )
        """)
        conexion.commit()