from abc import ABC, abstractmethod
class shap(ABC):
	@abstractmethod
	def area(self):
		pass

	@abstractmethod
	def perimater(self):
		pass

class rectangle(shap):
	def __init__(self,l,b):
		self.l=l	
		self.b=b

	def area(self):
		return self.l * self.b

	def perimater(self):
		return 2 *(self.l + self.b)

r=rectangle(20,30)
print(r.area())
print(r.perimater())					 