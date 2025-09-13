# Chat TCP con Threads (Servidor y Cliente)

Este repositorio contiene un chat simple por consola usando sockets TCP y hilos (threads) en Python:

- `server_thread.py`: servidor concurrente que acepta múltiples clientes y retransmite (broadcast) los mensajes.
- `cliente_thread.py`: cliente interactivo por consola que envía y recibe mensajes en paralelo.

## Requisitos

- Python 3.8+
- No requiere dependencias externas.

## Ejecución

1) Inicia el servidor en una terminal:

```bash
python3 server_thread.py
```

2) En otra(s) terminal(es), ejecuta el cliente y elige un nickname cuando lo pida:

```bash
python3 cliente_thread.py
```

3) Escribe tus mensajes y presiona Enter para enviarlos.

- Para salir desde el cliente, escribe: `/salir`

## Detalles de implementación

### Servidor (`server_thread.py`)

- Escucha en `HOST = 127.0.0.1`, `PORT = 12345`.
- Mantiene un diccionario de clientes conectados protegido con `threading.Lock()`.
- Difunde (broadcast) los mensajes a todos los clientes salvo el emisor.
- Maneja desconexiones limpias y forzadas (intenta retirar clientes que fallan al enviar).

Comandos clave:
- Acepta conexiones en bucle (`server.accept()`), pide el nickname y arranca un hilo por cliente (`handle`).
- Usa `broadcast(mensaje, client)` para enviar el mensaje al resto.

### Cliente (`cliente_thread.py`)

- Solicita un nickname al iniciar.
- Intenta conectar hasta 3 veces con `127.0.0.1:12345`.
- Ejecuta dos hilos: uno para recibir (`recibir`) y otro para escribir (`escribir`).
- Para salir, el usuario puede escribir `/salir`.

Protocolo simple:
- El servidor primero envía "Nickname". El cliente responde con el nickname.
- Los mensajes se envían como "<nickname>: <texto>".

## Configuración (HOST/PORT)

- Servidor: edita las constantes `HOST` y `PORT` al inicio de `server_thread.py`.
- Cliente: ajusta la dirección en `cliente_thread.py` dentro de `client.connect(("127.0.0.1", 12345))`.

Asegúrate de que el firewall permite el puerto elegido si ejecutas fuera de `localhost`.

## Notas

- Detén el servidor con `Ctrl+C` (maneja `KeyboardInterrupt`).
- Este ejemplo está pensado para entorno local y propósitos educativos.
- Los mensajes no se cifran ni se autentican; no usar en producción tal cual.

