#Ask the user to enter several numbers. 
#Then find and 
#print the smallest number from the list (without using the min() function).

lis = []
print("Enter a number:")
x = int(input())


for i in range (0 ,x):
    y = int(input())
    lis.append(y)
    
    
Min = lis[0]
for i in lis:
    if (i < Min ):
        Min = i
        
print("samllest number")
print(Min)

