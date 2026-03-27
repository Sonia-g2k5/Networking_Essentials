import math
ip=input("Enter the IP address:")
subnet=int(input("Enter the Number of subnets:"))
cls=''
ip_addr=ip.split('.')
net=str(ip_addr[0])
if(net=="10"):
        cls="A"
        subnet_mask="255.0.0.0"
elif(net=="172"):
        cls="B"
        subnet_mask="255.255.0.0"
elif(net=="192"):
        cls="C"
        subnet_mask="255.255.255.0"
print("Class:",cls)
print("Default Subnet_mask:",subnet_mask)

bits=math.ceil(math.log2(subnet+2))
print("Number of bits required:",bits)

n=7
new_subnet=0
for i in range(0,bits):
    new_subnet+=pow(2,n)
    n-=1

sub_mask=subnet_mask.split('.')
indexes = [i for i, x in enumerate(sub_mask) if x == '0']
pos=indexes[0]
sub_mask[pos]=new_subnet
print("New subnet mask:",''.join(str(i)+'.' for i in sub_mask))


subnets=pow(2,bits)
print("Number of subnets:",subnets)

binary_mask = '.'.join(f"{int(octet):08b}" for octet in sub_mask)

ones_count=binary_mask.count('0')
print("Number of hosts per subnet:",2**ones_count-2)
