import socket 
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
address=('127.0.0.1',65432)
s.connect(address)

while True:
    inp=input("Enter the message:")
    inputs=inp.encode()
    s.send(inputs)

s.close()
