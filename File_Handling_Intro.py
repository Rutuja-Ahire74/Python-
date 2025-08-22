# file Handling Permission 
# file Handling refers to a process of operations performed on file 
# such as creating ,opening,reading writting and closing using 
# programing Interface

#permission Requirment foe a files
#Read
#write
#Execute

#open Function 
#Mode   : read - "r"
#        : read Binary "rb"
#         :read write - "r+"
#          :read binary write - "rb+"
#          :write - "w"
#          :write binary - "wb"
#           :write read mode - "w+"
#           :append - "a"

#close function 

def main():
    
    file = open("gradesop.txt","r")
    content = file.read()
    print(content)
    print("--------------------")
    
    with open("gradesop.txt","r") as f:
        print(f.readlines())
        for i in f.readlines():
            print(i)
            
            
    f.close()
    file.close()
    
    
if __name__ == "__main__":
    main() 