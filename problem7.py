# class student :
#     def __init__(self,name,rollno):
#         self.name=name
#         self.rollno=rollno
#         print("Name:",name)
#         print("Roll No:",rollno)
# s1=student("Yuvraj",101)

# class student :
#     def __init__(self,name,rollno,marks,n1,n2,n3):
#         self.n3=n3
#         self.total= n1+n2+n3
#         self.percentage=(self.total/300)*100
#         self.show_report()


class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name
        self.attendance = 0
        print("\nEmployee Created Successfully!")

    def mark_present(self):
        self.attendance += 1
        print(f"{self.name} is marked present. Total days = {self.attendance}")

    def show_details(self):
        print("\n--- Employee Details ---")
        print("Employee ID: ", self.emp_id)
        print("Name:        ", self.name)
        print("Days Present:", self.attendance)



id_input = input("Enter Employee ID: ")
name_input = input("Enter Name: ")


emp1 = Employee(id_input, name_input)


emp1.mark_present()  
emp1.mark_present()  
emp1.mark_present()  

emp1.show_details()

         
       
