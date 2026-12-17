import socket

s=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
remote_host = 'google.com'
remote_ip = socket.gethostbyname(remote_host)
remote_port = 80

print(f'Nome host: {remote_host}: {remote_ip}')

s.connect( (remote_ip, remote_port)  )

request = ("GET / HTTP/1.1\r\n"
           "Host: google.com\r\n"
           "Connection: close\r\n"
           "\r\n")

s.sendall( request.encode() )

chunks = []

while True:
    blocco = s.recv(4096)
    if not blocco:
        break
    chunks.append(blocco)

response = b''.join(chunks)

print (response.decode())

s.close()

