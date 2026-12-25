class vehicle:
	def __init__(self,brand:str):
		self.brand=brand

	def start(self):
		print(f"{self.brand} is starting...")
class car(vehicle):
	def drive(self):
		print(f"{self.brand} is driving..")	


v=car("Maruti")
v.start()
v.drive()

