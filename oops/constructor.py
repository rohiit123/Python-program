class Student:

	def __init__(self,id:int,name:str,age:int,gender:str):
		self.id=id
		self.name=name
		self.age=age
		self.gender=gender

	def display_student(self):
		print(f"id={self.id}")
		print(f"name={self.name}")
		print(f"age={self.age}")
		print(f"genser={self.gender}")

student1=Student(1,"Rohit",21,"Male")
student1.display_student()
print("\n")
student2=Student(2,"Moon",20,"Female")
student2.display_student()
