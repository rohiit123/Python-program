class Student:
    id=0
    name=""
    age=0
    gender=""


    def student_set(self,id:int,name:str,age:int,gender:str):
        self.id=id
        self.name=name
        self.age=age
        self.gender=gender

    def display_student(self):
        print(f"Id={self.id}")
        print(f"name={self.name}")
        print(f"age={self.age}")
        print(f"gender={self.gender}")

       
student1=Student()
student2=Student()
student1.student_set(1,"Rohit",21,"Male")
student1.display_student()            
print("------------------------------------")
student2.student_set(2,"Moon",20,"Female")
student2.display_student()

