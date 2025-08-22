#Let the user enter some numbers. Count how 
#many are positive and how many are negative, and print both counts.

lis = []
print("Enter a number")
x = int(input())

for i in range (0 ,x):
    y = int(input())
    lis.append(y)
    
p = 0
n = 0 
for j in lis :
    if ( j < 0 )  :
        n = n+1        
        print("Negative",j)
    else :
        p = p+1
        print("Positive",j) 
        
print("Positive number in lits are" , p)
print("Negative number in lits are" , n)
              
        
 