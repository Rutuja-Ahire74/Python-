#ADD Student
#Calculate Avg Student marks
#Display Toppers
#Display All Student
print("--------Welcome to DSDA Student Grading System-------")
print("Please Choose one of the Following Options :")
print("     1. Add A Student.")
print("     2. Calculate and Display Average Student Marks. ")
print("     3. Display All Toppers ")
print("     4. Diaplay All Student")
print("     5. Exit")

Student_data = dict()
distinct_student_id = set()


while True:
    Option = int(input("Enter Your Choice:"))
    if Option == 1:
        student_id = int(input("enter student id : "))
        if student_id in distinct_student_id :
            print("enter student ID ,Already exist please try again")
            continue 
        
        else:
            distinct_student_id.add(student_id)
            student_name = input("Enter Student Name : ")
            student_age = input("Enter Student age : ")
            student_marks_string  = input("Enter student marks comma seperated : ")
            student_marks = [int(marks.strip()) for marks in student_marks_string.split(",")]
            
            individual_stud = dict()
            individual_stud["Name"] = student_name
            individual_stud["age"] = student_age
            individual_stud["Marks"] = student_marks
            
            Student_data[student_id] = individual_stud
            
            print()
            print("Student data for ID",student_id ,"Is added successfully !!!")
            print()          
            
     
        
    elif Option == 2:
      if Student_data is None: 
          print("No Student Data Found !!! 🙌")
      
      else:
        total = 0
        for sid in Student_data:
           total = total +sum(Student_data[sid]["marks"])
           
        Student_count = len(Student_data)
        class_average = round(total / Student_count,2)
        print("Average Score of the class is :",class_average)
     
      
    elif Option == 3:
      if Student_data is None: 
          print("No Student Data Found !!! 🙌")
      else :
          max_marks = -1
          topper_id = None
          for sid in Student_data:
            # sid = 102
            total = sum(Student_data[sid]["marks"])
          
          if total > max_marks:
            max_marks = total 
            topper_id = sid 
    elif Option == 4:
      
      
      
      
         print("---------------Student database-----------")
         if Student_data is None: 
          print("No Student Data Found !!!")
         else :
          max_marks = -1
          topper_id = None
            
         for std_id , student_info in Student_data.items():
            print("Student ID :" ,std_id)
            for key , value in student_info.items():
                 print("Student",key,":",value)
                 
            print()
            print("---------------------")
            print()   
    elif Option == 5:
      break
    else:
      print("-------INVALID INPUT-------")
      print("Please Choose one of the Following Options :")
      print("     1. Add A Student.")
      print("     2. Calculate and Display Average Student Marks. ")
      print("     3. Display All Toppers ")
      print("     4. Diaplay All Student")
      print("     5. Exit")

print("Thank you for using DSDA Student Grading System, Have a nice day ")

