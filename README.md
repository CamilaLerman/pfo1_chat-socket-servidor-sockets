📌 Chat Cliente-Servidor con Sockets y SQLite

Proyecto desarrollado como parte de la Propuesta Formativa Obligatoria (PFO1) de la materia Programación sobre Redes.

🎯 Objetivo
    Implementar un sistema básico de comunicación cliente-servidor utilizando sockets en Python, 
    permitiendo el envío de mensajes y su almacenamiento en una base de datos SQLite.

🖥️ Funcionalidades
    🔹 Servidor
        Escucha conexiones en localhost:5000
        Acepta clientes y recibe mensajes
        Almacena cada mensaje en una base de datos SQLite con:
            id
            mensaje
            fecha_envio
            ip_cliente
        Manejo de errores (conexión, base de datos, etc.)
        Responde al cliente con confirmación y timestamp

    🔹 Cliente
        Se conecta al servidor
        Permite enviar múltiples mensajes
        Finaliza al escribir "exito"
        Muestra la respuesta del servidor


🛠️ Tecnologías utilizadas
    Python 3
    Sockets (TCP/IP)
    SQLite (sqlite3)

▶️ Ejecución

    Ejecutar el servidor:
    python server.py

    En otra terminal, ejecutar el cliente:
    python cliente.py
    Enviar mensajes desde el cliente.



📂 Estructura del proyecto
├── server.py
├── cliente.py
├── mensajes.db

💡 Notas
    El servidor permanece activo esperando nuevas conexiones.
    La base de datos se genera automáticamente al iniciar el servidor.
    Se recomienda eliminar mensajes.db si se realizan cambios en la estructura de la tabla.