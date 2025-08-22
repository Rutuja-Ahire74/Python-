## Logical Operators ##
# "and" : Both or all conditions are True then it retuen True
# "OR" : One of the condition is true it retuen True 
# "not" : True retuen false and false retuen True

## Grades ##
# A grade - 80 to 100 
# B GRADE - 60 TO 80 
# C grade - 40 to 60
# D grade - 35 to 40
# F grade - below 35 
# Invalid marks -about 100 and below 0 

Marks = 80 

if Marks < 0 or Marks > 100:
    print ("Invalid Marks ")
elif Marks< 100 and Marks >= 80:
    print("A Grade")
elif  Marks< 80 and Marks >= 60:
    print("B Grade") 
elif Marks < 60 and Marks >= 40:
    print("C Grade")    
elif Marks < 40 and Marks >= 35:
    print ("D Grade")
else :
    print (" F Grade")     
    
        