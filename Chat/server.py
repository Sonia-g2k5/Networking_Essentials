import socket
socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
socket.bind(('127.0.0.1', 65432))
socket.listen()
conn, addr = socket.accept()
print('Connected by', addr)

while True:
    data=conn.recv(1024)
    print(data.decode())
    inp=input("Enter the message:")
    conn.send(inp.encode())
    
conn.close()
socket.close()
