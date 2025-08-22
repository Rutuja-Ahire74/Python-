# def Disply(no)
#cut = 0
#while (cut < no):
 #   print("Hello :",cut)
  #  cut = cut+1
    
#Display(4)


# Introduction to Recursion 
# inport sys

#print(sys.getrecursionlimit())
#def display(no):
 #   cnt = 0
  #  while(cut<no):
   #     print("hello:",cut)
    #    cut + 1
     #   display1(no)
#display(4)

# Actual Recursion

def Display2(no):
    if no > 0:
        print("Hello",no)
        no = no-1
        Display2(no)
Display2(5)