import socket

# 1. Creazione della socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM )

# 2. Connessione al server remoto
remote_ip = '127.0.0.1'
remote_port = 8000
s.connect( (remote_ip, remote_port)  )

while True:
    # 3. Invio messaggio
    msg = input('>> ').strip()
    s.sendall(msg.encode())
    if msg == 'exit':
        break

# 4. Chiusura del socket
s.close()

