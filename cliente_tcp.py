import socket


target_host = "www.google.com"
target_port = 80

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

cliente.connect((target_host, target_port))

cliente.send(b"GET / HTTP/1.1\r\nHost: google.com\r\n\r\n")

response = cliente.recv(4096)

print(response.decode())
cliente.close()