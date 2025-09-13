import threading, socket , time

nickname = input("Elige tu nickname:...")
def conectar_cliente():
    for intentos in range(3):
        try:
            client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client.connect(('127.0.0.1',12345))
            print("Conectando ...")
            return client
        except ConnectionRefusedError:
            print("Error al conectar con el servidor ... \n")
            print(f"Reintentando...\n")
            time.sleep(3)


client = conectar_cliente()

def recibir():
    while True:
        try:
            mensaje  = client.recv(1024).decode()
            if mensaje == 'Nickname':
                client.send(nickname.encode())
            elif mensaje:
                print(mensaje)
            else:
                break
        except OSError:
            print("Haz dejado el chat...")
            break
        except Exception as e:
            print(f"Ha ocurrido un error: {e}")
            break

def escribir():
    while True:
        try:
            mensaje = f'{nickname}: {input("")}'
            if mensaje[len(nickname)+2:] == '/salir':
                break
            else:
                client.send(mensaje.encode())
        except Exception as e:
            print(f"Error al enviar mensaje: {e}")
            break
    
    client.close()

try:
    receive_thread = threading.Thread(target=recibir)
    receive_thread.start()

    write_thread = threading.Thread(target=escribir)
    write_thread.start()

    receive_thread.join() 
    write_thread.join()

except:
    print("Saliste del chat...")
    client.close()