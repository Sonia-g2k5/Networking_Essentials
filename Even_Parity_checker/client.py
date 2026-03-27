import socket 
input=input("Enter the data:")
data=list(map(int,str(input)))
count=0
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
address=('127.0.0.1',65432)
s.connect(address)
for i in data:
    if(i==1):
        count+=1
if (count%2==0):
    data.append(0)
else:
    data.append(1)
bit=''.join(str(i) for i in data)
print("The data sent is:",bit)



byte= bit.encode('utf-8')

s.send(byte)

received=s.recv(1024)
print(received.decode('utf-8'))
