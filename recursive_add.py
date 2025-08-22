#write a program to add all number upto the given number

def Add(no):
    print("No",no)
    if no <= 0:
        return 0
    else:
        return(no + Add(no-1))
    Ans = add(4)
    print("Ans of summation:",Ans)
    