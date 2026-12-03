import socket

# 1. Creazione della socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. binding
local_host = "127.0.0.1"
local_port = 8000
s.bind( (local_host, local_port) )
print(f'Socket creata e associata a {local_host}:{local_port}')

# 3. Ascolto (listen)
s.listen ( 10 )
print('Socket in ascolto')

# 4. Accettare la connessione
print('Attesa ...')
conn, addr = s.accept()
ip_remote = addr[0]
port_remote = str(addr[1])
print(f'Connessione da {ip_remote}:{port_remote}')


# 5. Ricezione del messaggio e risposta (half-duplex)
while True:
    msg = conn.recv(4096).strip().decode()
    if msg == 'ctrl-c':
            break
    if not msg:
        break
    print(f'Client >> {msg}')

    if msg == 'exit':
        break

    # Il server risponde solo dopo aver ricevuto un messaggio
    response = input('Server >> ').strip()
    conn.sendall(response.encode())
    if response == 'exit':
        break

# 6. Chiusura delle socket
print('Chiusura della connessione')
conn.close()
s.close()