import random
# To - do list 
# class - Banking_class
# object 
# create account -  saving , current , salary 
# cash Deposit -
# cash withdrawal
# loan : cal SI , cal EMI,
# fd : calculate SIP CALUCATE amount 
# display information 
# close account


     
    #  {
    #      Acc_No : {
    #          Accound_Holder_Nmae :val;
    #          branch_name : val,
    #          IFSC_Code:Val 
    #          Account_type : val(saving , current),
    #          Account_Balance:val
    #      }
    #  }
    
    
class Bank:
        Bank_Nmae = "MJ CO OP.Bank Ltd"
        ROI = 6.8
        Bank_capital = 1000000
       
        
        global acc_no_set
        acc_no = set()
        
        global cust_data
        cust_data = dict()
        
        global branch_dict
        
        branch_dict = {
            1012001 : "Katraj",
            2021001 : "Dhayri",
            3023088 : "karve nagar",
            6903455 : "Chandni chowk",
            5035646 : "Koregav park"
        }
        
       
        
        def Generate_Account_Number(self):
            random.randint(10000000,99999999)
        
        
        
        def create_Account(self):
            Account_no= self.Generate_Account_Number()
            if Account_no in acc_no_set:
                Account_no =  self.Generate_Account_Number()
            else:
                print("Enter Generated Account no is",Account_no)
                acc_no_set.add(Account_no)
            
            
            individual_cust_Dict = dict()
            cust_name = input("Enter customer Name:")
            cust_Acc_Choice = int(input("""Choose Account type \n
                                      \t Enter 1.Saving Account  \n
                                      \t Enter 2.Current Account """))
            
            
            if cust_Acc_Choice == 1:
                cust_Acc_Type ="Saving"
            elif cust_Acc_Choice == 2:
                cust_Acc_Type = "Current"
            else :
                print("You have Enterd wrong Input hence by default saving is selected")
                cust_Acc_Type = "saving"
                
                branch_input = input(""" choose your nearest Branch :\n
                                Enter 1 - katraj \n
                                Enter 2 - Dhayri \n
                                Enter 3 - Karve nagar \n
                                Enter 4 - Chandni chowk \n
                                Enter 5 - karegav park """)
                
                if branch_input == 1 :
                    IFSC_code = 1012001 
                    
                    branch = "Katraj"
                    
                elif branch_input == 2 :
                    IFSC_code = 2021001 
                    branch = "Dhayri"
                    
                elif branch_input == 3 :
                    IFSC_code = 3023088 
                    branch = "Karve nagar"
                    
                elif branch_input == 4 :
                    IFSC_code = 6903455
                    branch = "Chandni chowk"
                    
                elif branch_input == 5 :
                    IFSC_code =  5035646
                    branch = "Koregav park"
                
                else :
                    print("Unfortunately ! , you have selected worg hence Branch koregav park is selcted")
                    IFSC_code = branch_dict.get ("Koregav park")
                    branch = "koregav park "
                    
                Account_balance = 0
                    
                individual_cust_Dict["Account_Holder_Name "] = cust_name
                individual_cust_Dict["Account_Type "] = cust_Acc_Type 
                individual_cust_Dict["Branch "] = branch
                individual_cust_Dict["IFSC_CODE"] = IFSC_code
                individual_cust_Dict["Account_Balance "] = Account_balance
                
                cust_data[Account_no] = individual_cust_Dict
            
        
        
        def Deposit_Account(self):
            pass
        
        
        def withdraw_Account(self):
            pass
        
    
        
        def calculate_SI(self):
            pass
        
        def calculate_EML(self):
            pass
        
        def display_Account_info(self):
            pass
        
        def calculate_projected_fd_Amound(self):
            pass
        
        def Delete_Accound(self):
            pass
        
        
        def main():
            print("----------welcome----------")
            print("")
            
        if __name__=="__main__":
            main()
        
    
    
    
    