# CLIENT HALF-DUPLEX
import socket

HOST = input("Inserisci IP host: ")
PORT = int(input("Inserisci porta host: "))

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))
print(f"Connesso al server {HOST}:{PORT}")

while True:
    # --- FASE 1: il client TRASMETTE ---
    msg = input(">> ").strip()
    s.sendall(msg.encode())
    if msg.lower() == "exit":
        break

    # --- FASE 2: il client RICEVE (tocca al server) ---
    data = s.recv(4096)
    risposta = data.decode().strip()
    print(f"Server: {risposta}")
    if risposta.lower() == "exit":
        break

print("Chat chiusa")
s.close()

