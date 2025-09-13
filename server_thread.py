import socket, threading




HOST = '127.0.0.1'
PORT = 12345

lock = threading.Lock()

#Se crea el server
server = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
server.bind((HOST,PORT))
server.listen()


clientes = {}

def sacar_cliente(cliente):
    try:
        with lock:
            nickname = clientes[cliente]
            del clientes[cliente]
            cliente.close()
        print(f"{nickname} salio")
        broadcast(f'{nickname} dejo el chat...'.encode(),cliente)
        print(f"\nClientes conectados : {len(clientes)}")
    except:
        print('No se pudo sacar cliente')

def broadcast(mensaje, client):
        with lock:
            print(f"[LOCK] {threading.current_thread().name} obtuvo el lock")
            for cliente in clientes.keys():
                if cliente != client:
                    try:
                            cliente.send(mensaje)
                    except:
                        sacar_cliente(cliente)
            print(f"[UNLOCK] {threading.current_thread().name} liberó el lock")

def handle(client):
    while True:
        try:
            mensaje = client.recv(1024)
            if mensaje:
                broadcast(mensaje,client)
            else:
                break
        except:
            print("error al manejar cliente")
            break
    sacar_cliente(client)

def recibir():
    while True:
        client , address = server.accept()
        client.settimeout(10)
        try:
            client.send('Nickname'.encode())
            nickname = client.recv(1024).decode()
            client.settimeout(None)
        except socket.timeout:
            print("Cliente no envio su nickname")
            client.close()
            continue

        with lock:
            clientes[client]= nickname

        print(f"Nickname of the client is: {nickname} ")
        broadcast(f"{nickname} se unio al chat...".encode(),client)
        client.send(f"Conectado al servidor como {nickname}".encode())
        print(f"\nClientes conectados : {len(clientes)}")

        thread = threading.Thread(target= handle, args=(client,), daemon=True)
        thread.start()



print('Servidor abierto...')
try:
    recibir()
except KeyboardInterrupt:
    print("\nServidor interrumpido")
finally:
    clientes.clear()
    print("\nServidor Cerrado")
    server.close()


