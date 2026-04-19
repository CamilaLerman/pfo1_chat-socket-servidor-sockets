import socket
import sqlite3
from datetime import datetime 

#--------------------------
#Configuración del servidor
#--------------------------
HOST = "0.0.0.0"
PORT = 5000
DB_NAME = "mensajes.db"

#--------------------------
#Inicializar base de datos
#--------------------------
def inicializar_db():
    try:
        conexion = sqlite3.connect(DB_NAME)
        cursor = conexion.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS mensajes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                mensaje TEXT,
                fecha_envio TEXT,
                ip_cliente TEXT
            )
        """)
        conexion.commit()
        conexion.close()
    except sqlite3.Error as e:
        print(f"Error al crear la base de datos: {e}")


#------------------------------------
#Guardar mensajes en la base de datos
#------------------------------------

def guardar_mensaje(mensaje,ip_cliente):
    try:
        conexion = sqlite3.connect(DB_NAME)
        cursor = conexion.cursor()
        fecha_evio= datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute("INSERT INTO mensajes (mensaje, fecha_envio, ip_cliente) VALUES (?, ?, ?)", (mensaje, fecha_evio, ip_cliente))
        conexion.commit()
        conexion.close()
        
        return fecha_evio
        
    except sqlite3.Error as e:
        print(f"Error al guardar el mensaje en la base de datos: {e}")
        return None

#--------------------
#Inicializar socket
#--------------------

def inicializar_socket():
    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)
        
        print(f"Servidor escuchando en {HOST}:{PORT}")
        return server_socket
    
    except socket.error as e:
        print(f"Error al crear el socket: {e}")
        return None

#--------------------
#Manejo del cliente
#--------------------
def manejar_cliente(cliente_socket, cliente_adress):
    print(f"Cliente conectado desde {cliente_adress}")
    
    try:
        while True:
            data = cliente_socket.recv(1024).decode()
            if not data:
                break
            print(f"Mensaje recibido de {cliente_adress}: {data}")
                    
            timestamp= guardar_mensaje(data,cliente_adress[0])
            
            if timestamp:
                respuesta=f"Mensaje recibido: {timestamp}"
            else:
                respuesta= "Error al guardar el mensaje en la base de datos"
                
            cliente_socket.sendall(respuesta.encode())
    except Exception as e:
        print(f"Error al manejar al cliente: {e}")
    finally:
        cliente_socket.close()
        print (f"Conexión con el cliente {cliente_adress} cerrada")

#------------------
#Aceptar conexiones
#------------------

def aceptar_conexiones(server_socket):
    while True:
        try:
            cliente_socket, cliente_address = server_socket.accept()
            manejar_cliente(cliente_socket, cliente_address)
        except Exception as e:
            print(f"Error al aceptar la conexión: {e}")


#-----------------
#Función principal
#-----------------

if __name__ == "__main__":
    inicializar_db()
    server_socket = inicializar_socket()
    if server_socket:
        aceptar_conexiones(server_socket)