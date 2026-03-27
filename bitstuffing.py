input = (input("Enter the bit:"))
bit = list(map(int, str(input)))
print(bit)
count=0
out=[]
for i in bit:
    
    if(i==1):
        count+=1
        out.append(i)
        if((count)==5):
            out.append(0)
            count=0
    if(i==0):
        out.append(i)
        count=0

print("Bitstuffing",out)
de=[]
count=0
for i in out:
    if(i==1):
        count+=1
        de.append(i)
    else: 
        if(count==5):
            count=0  
        else:
            de.append(i)
            count=0
print("Destuffing:",de)
print("Bitstuffing",''.join(str(i) for i in out))
print("Destuffing:",''.join(str(i) for i in de))
