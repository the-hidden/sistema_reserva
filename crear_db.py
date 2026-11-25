import os
import sqlite3
from config import DATABASE, DATA_DIR

def crear_directorio():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def crear_base_datos():
    crear_directorio()
    conexion = sqlite3.connect(DATABASE)
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS espacios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL UNIQUE,
            nombre TEXT NOT NULL,
            tipo TEXT NOT NULL,
            capacidad INTEGER NOT NULL,
            ubicacion TEXT ,
            estado TEXT NOT NULL)
    """)
    conexion.commit()
    conexion.close()

def insertar_datos_prueba():
    conexion = sqlite3.connect(DATABASE)
    cursor = conexion.cursor()
    cursor.execute("SELECT COUNT(*) FROM espacios")
    cantidad = cursor.fetchone()[0]

    if cantidad == 0:
        espacios = [
            ("LAB-01", "Laboratorio de Computo 1", "Laboratorio", 30, "Edificio A - Niver 1", "DISPONIBLE"),
            ("AUL-01", "Aula 101", "Aula", 25, "Edificio C - Niver 1", "DISPONIBLE"),
            ("SUM-01", "Salón de Usos Múltiples", "Auditorio", 100, "Edificio Principal", "DISPONIBLE")
        ]

        cursor.executemany("""
            INSERT INTO espacios (codigo, nombre, tipo, capacidad, ubicacion, estado)VALUES (?, ?, ?, ?, ?, ?)
        """, espacios)

        conexion.commit()
        print("Datos de prueba insertados correctamente.")

    else:
        print("La base de datos ya contiene espacios.")

    conexion.close()

def main():
    crear_base_datos()
    insertar_datos_prueba()

    print()
    print("Base de Datos creada correctamente")
    print("Ubicacion:", DATABASE)


if __name__ == "__main__":
    main()