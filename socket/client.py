import socket

# 1. Creazione della socket
print('client in esecuzione ...')
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM )

# 2. Connessione al server remoto
remote_ip = '127.0.0.1'
remote_port = 8000						
s.connect((remote_ip, remote_port))

print(f'Connesso a {remote_ip}:{remote_port}')

while True:

	# 3. Invio messaggio
	msg = input('Cliente >> ').strip()
	s.sendall(msg.encode())
	if msg == 'ctrl-c':
		break
	if msg == 'exit':
		break

	# 4. Attesa della risposta prima del prossimo invio
	response = s.recv(4096).strip().decode()
	if not response:
		break
	print(f'Server >> {response}')
	if response == 'exit':
			break

# 5. Chiusura del socket
s.close()	