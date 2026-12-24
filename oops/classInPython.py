class Student:
    id=0
    name=""
    age=0
    gender=""


    def student_set(self):
        self.id=int(input("Enter student id:"))
        self.name=input("Enter student name:")
        self.age=int(input("Enter student age:"))
        self.gender=(input("Enter student gender:"))

    def display_student(self):
        print(f"Id={self.id}")
        print(f"name={self.name}")
        print(f"age={self.age}")
        print(f"gender={self.gender}")

       
student1=Student()
student2=Student()
student1.student_set()
student1.display_student()            
print("------------------------------------")
student2.student_set()
student2.display_student()

