import mysql.connector

#Conexión con la BDD
def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="db_usuarios"
    )

def crear_usuario(nombre, email):
    db = conectar()
    cursor = db.cursor()
    sql = "INSERT INTO usuarios (nombre, email) VALUES (%s, %s)"
    cursor.execute(sql, (nombre, email))
    db.commit()
    print(f"✅ Usuario {nombre} creado.")
    db.close()

#Obtener todos los usuarios
def leer_usuarios():
    db = conectar()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM usuarios")
    resultados = cursor.fetchall()
    print("\n--- Lista de Usuarios ---")
    for u in resultados:
        print(f"ID: {u[0]} | Nombre: {u[1]} | Email: {u[2]}")
    db.close()

#Actualizar email por ID
def actualizar_usuario(id_usuario, nuevo_email):
    db = conectar()
    cursor = db.cursor()
    sql = "UPDATE usuarios SET email = %s WHERE id = %s"
    cursor.execute(sql, (nuevo_email, id_usuario))
    db.commit()
    print(f" Usuario {id_usuario} actualizado.")
    db.close()

#Borrar al usuario
def borrar_usuario(id_usuario):
    db = conectar()
    cursor = db.cursor()
    sql = "DELETE FROM usuarios WHERE id = %s"
    cursor.execute(sql, (id_usuario,))
    db.commit()
    print(f" Usuario {id_usuario} eliminado.")
    db.close()

# -- Prueba del Crud --
# --- MENÚ INTERACTIVO ---
def menu():
    while True:
        print("\n--- GESTIÓN DE USUARIOS ---")
        print("1. Crear usuario")
        print("2. Ver usuarios")
        print("3. Actualizar usuario")
        print("4. Borrar usuario")
        print("5. Salir")
        
        opcion = input("Elige una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            email = input("Email: ")
            crear_usuario(nombre, email)
        elif opcion == "2":
            leer_usuarios()
        elif opcion == "3":
            id_user = input("ID del usuario a modificar: ")
            nuevo_email = input("Nuevo Email: ")
            actualizar_usuario(id_user, nuevo_email)
        elif opcion == "4":
            id_user = input("ID del usuario a borrar: ")
            borrar_usuario(id_user)
        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            print("Opción no válida")

if __name__ == "__main__":
    menu()