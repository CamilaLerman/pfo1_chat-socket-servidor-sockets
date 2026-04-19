import socket

HOST = '127.0.0.1'
PORT = 5000

def iniciar_cliente():
    try:
        #Configuracion de socket del cliente:
        cliente_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente_socket.connect((HOST, PORT))
        
        print("Estas contectado al servidor. Cuando quieras salir escribí 'exito'")
        
        while True:
            mensaje = input("Ingresa un mensaje: ")
            if mensaje.lower() == 'exito':
                break
            cliente_socket.sendall(mensaje.encode())
            respuesta = cliente_socket.recv(1024).decode()
            print(f"Respuesta del servidor: {respuesta}")
        
        cliente_socket.close()
    except Exception as e:
        print(f"Error al iniciar el cliente: {e}")
    except ConnectionRefusedError:
        print("No se pudo conectar al servidor.")
        
if __name__ == "__main__":
    iniciar_cliente()