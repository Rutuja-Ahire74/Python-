# Accept a number as size 
# put them into loop 
# only add even number to list and dont add odd number
# Add even number equal to given size 
# Display list



lis = []
print("ENTER A NUMBER")
X = int(input())

i = 0

while i < X :
    print("remaining size", X - i)
    print("Enter a number to add in list")
    
    y = int(input())
    if (y % 2) == 0 :
        print("Number a added")
        lis.append(y)
        i=i +  1
    else :
        print("number is odd can not in list ")        
    print(lis)
        
    
    
    
