import sqlite3

conexion = sqlite3.connect("sistema_equipos.db")
print("Conexion ejecutada :b")

cursor = conexion.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS equipo (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        serial TEXT UNIQUE NOT NULL,
        marca TEXT NOT NULL,
        modelo TEXT NOT NULL,
        mantenimiento_dia TEXT
    )
    """
)

conexion.commit()

query_insert = "INSERT INTO equipo (serial, marca, modelo, mantenimiento_dia) VALUES (?, ?, ?, ?)"

datos = ("CEL001", "Samsung", "Galaxy S21", "2026-07-01")
cursor.execute(query_insert, datos)

datos = ("CEL002", "Apple", "iPhone 13", "2026-07-05")
cursor.execute(query_insert, datos)

datos = ("CEL003", "Xiaomi", "Redmi Note 11", "Pendiente")
cursor.execute(query_insert, datos)

conexion.commit()

cursor.execute("SELECT * FROM equipo")
equipos = cursor.fetchall()

for equipo in equipos:
    print(equipo)

conexion.close()