import sqlite3 as dbapi

def main():
    bbdd = dbapi.connect("bd.sqlite3")
    cursor = bbdd.cursor()
    
    # Create table if it does not exist
    cursor.execute("""CREATE TABLE IF NOT EXISTS empleados (
        dni TEXT PRIMARY KEY,
        nombre TEXT,
        departamento TEXT
    )""")
    
    # Insert data into the table
    cursor.execute("""INSERT INTO empleados (dni, nombre, departamento)
    VALUES ('12345678-A', 'Manuel Gil', 'Contabilidad')
    ON CONFLICT(dni) DO NOTHING""")
    
    bbdd.commit()
    
    # Select data from the table
    cursor.execute("""SELECT * FROM empleados
    WHERE departamento='Contabilidad'""")
    
    for tupla in cursor.fetchall():
        print(tupla)
    
    # Close the connection
    cursor.close()
    bbdd.close()

if __name__ == "__main__":
    main()