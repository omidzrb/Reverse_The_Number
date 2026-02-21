'''
sum=0
#for i in range(0,20):
x=int(input())
for i in range(0,100):
    x=x/10
    sum=sum+1
    if(0<x<1):
        break

print(sum)

'''

x=int(input())
sum=0
while(x!=0):
    a=x%10
    x=int(x/10)
    sum=sum*10+a
print(sum)

