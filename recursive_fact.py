# write a program to add all number upto the given number

def facts(no):
    print("no",no)
    if no <= 0:
        return 1
    else:
        return(no*facts(no-1))
    
    ans = fact(5)
    print("Ans of factorial :",Ans)