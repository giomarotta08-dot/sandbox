# SERVER HALF-DUPLEX
import socket

HOST = "0.0.0.0"
PORT = 8000

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # evita "Address already in use"
s.bind((HOST, PORT))
s.listen(1)
print(f"Server in ascolto su {HOST}:{PORT}")

conn, addr = s.accept()
print(f"Connesso con {addr[0]}:{addr[1]}")

while True:
    # --- FASE 1: il server RICEVE (il client parla) ---
    data = conn.recv(4096)
    msg = data.decode().strip()
    print(f"Client: {msg}")
    if msg.lower() == "exit":
        break

    # --- FASE 2: il server TRASMETTE (tocca al server) ---
    risposta = input(">> ").strip()
    conn.sendall(risposta.encode())
    if risposta.lower() == "exit":
        break

print("Chat chiusa")
conn.close()
s.close()

