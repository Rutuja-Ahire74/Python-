#Take some numbers from the user and store them in a list. 
#Then calculate and print the total sum of all the numbers.

lis = []
print("Enter a number ")
x = int(input())

sum = 0
for i in range (0,x):
    y = int(input())
    lis.append(y)

for j in lis :
    sum = sum + j
print("enter a number ", sum)
    
    


    
    

