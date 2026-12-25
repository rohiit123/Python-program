class animal:
	def __init__(self,name:str,age:int):
		self.name:str=name
		self.age:int=age

	def speak(self):
		print(f"{self.name} is speaking")
	def sleep(self):
		print(f"{self.name} is sleeping")
class dog(animal):
	def bark(self):
		print(f"{self.name} is barking")

class cat(animal):
	def meow(self):
		print(f"{self.name} is meowing")

a=dog("Rocky",2)
c=cat("yuri",1)
c.sleep()
c.speak()
c.meow()
print("\n")
a.sleep()
a.speak()
a.bark()							