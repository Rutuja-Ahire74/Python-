#Take a list of numbers from the user. 
#Then ask for a number and check if it is present in the list.
#Print “Found” or “Not Found”.

 #l = eval(input("Enter list: "))
#n = int(input("Enter number to search: "))

#if n in l:
 #   print(n, "found at index", l.index(n))
#else :
 #   print(n, "not found in list")
 

 
lis = [1,2,4,80,9,7,65,23]
y = int(input("Enter a search number:"))

if y in lis :
    print("found",y)
else :
    print("Not found",y)


