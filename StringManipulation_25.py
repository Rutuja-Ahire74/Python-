# String is a collection of character

word = "Hello"

for i in word :
    print(i)
    
cnt = 0
for i in word:
    cnt = cnt + 1
print ("length of the word ", word , "is :",cnt)  


# Print capital word 
 
word = "HELlo"
x = 0 
for i in word:

    if ord(i) >= 65  and ord(i) <=90 :
        x = x + 1 
print ("Capital of the word", word , "is :" ,x) 

word = "HeLoWING"
output = ""
y = 0
for i in word :
   if ord(i) >= 97  and ord(i) <=122 :
        output = output + i 
        y= y + 1
        print(output)
print("count small word ", word , "is:",y)  


word = "Hello"   
output = ""
for i in word :
    output = i + output
    print (output) 
print("Reverse Order ",output) 
        
        
         
              