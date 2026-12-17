import socket

# 1. Creazione della socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

local_host = "0.0.0.0"
local_port = 8000
# 2. binding -> associare la socket all'IP e alla porta
s.bind(  (local_host, local_port)    )
print(f'Socket creata e associata a {local_host}:{local_port}')

# 3. Ascolto (listen)
s.listen ( 10 )
print('Socket in ascolto')

# 4. Accettare la connessione
print('Attesa ...')
conn, addr = s.accept()
ip_remote = addr[0]
port_remote =  str(addr[1])
print(f'Connessione da {ip_remote}:{port_remote}')

# 5. Ricezione del messaggio
while True:
    msg = conn.recv(4096).strip()
    msg = msg.decode()  # da bytes a stringa
    if msg == 'exit':
        break
    print (msg)

# 6. Chiusura delle scoket
conn.close()
s.close()
