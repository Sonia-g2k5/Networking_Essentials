import socket
socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
socket.bind(('127.0.0.1', 65432))
socket.listen()
conn, addr = socket.accept()
print('Connected by', addr)
byte = conn.recv(1024)
bit=byte.decode('utf-8')
data=list(map(int,str(bit)))
count=0
for i in data:
    if i==1:
        count+=1


if(count%2==0):
    conn.send(b'Data Accepted')
else:
    conn.send(b"Rejected")

conn.close()
socket.close()
