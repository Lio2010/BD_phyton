# Abrimos una conexión
import sqlite3

def mostrar_resultados_pilotos():

    con = sqlite3.connect("formula1.db")
    

    # Hacer la consulta

    cur = con.cursor()

    sql = "SELECT COUNT(*) AS total_resultados FROM resultado;"

    cur.execute(sql)

    resultado = cur.fetchall()

    con.close()

    print(resultado)

def insertar_piloto():
    con = sqlite3.connect("formula1.db")

    cursor = con.cursor()

    sql = "INSERT INTO piloto(nombre, apellido, nacionalidad, equipo_id) VALUES (?, ?, ?, ?)"

    nombre = input("Ingresa nombre de piloto")
    apellido = input("Ingresa apellido de piloto")
    nacionalidad = input("Ingresa Nacionalidad de piloto")
    equipo_id = int(input("Id del equipo"))

    cursor.execute(sql, (nombre, apellido, nacionalidad, equipo_id))

    con.commit()

    con.close()

mostrar_resultados_pilotos()
insertar_piloto()

