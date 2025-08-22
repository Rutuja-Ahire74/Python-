def Addition():
    print("Inside Function")

    No1 = 101
    No2 = 102
    Ans = No1 + No2
    return Ans

print("Before Function call")
summation = Addition()
print("After Fuction call ")

print(summation)

#def my_func()

#default Arguments are given no parmeters are received then the 
#values in function declaration will be used

def my_func(a=1,b=3):
    print(a,b)
    
my_func()


# postional Arguments
#Acceptance of values depend on position of arguments and accept in given sequence

def my_func(a= 1 ,b = 3):
    print(a,b)
    
my_func()

# keyword Argument
# based on keyword used in fuction call and function declaration 
# if arragumants in function declaration are used in function call then thoes 
# values will be used as per the keyword irrespective of the positin

def my_func(a=1,b=3):
    print(a,b)
    
my_func(b=20,a =10)
my_func()