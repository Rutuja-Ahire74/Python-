def main():
    try :
        No1 = int(input("Enter a number:"))
        No2 = int(input("enter a number:"))
    
        Ans = No1/No2 
    
        print(Ans)   
    except ZeroDivisionError as e :
        print("Inside Division by Zero Error ")
        print(e)
    except ValueError as e :
        print("Inside valus Error")
        print(e)
    except Exception as e :
        print("Inside Finally Block")
        
    finally :
        print("Inside Finaly Block")
    
if __name__ == "__main__":
    main()