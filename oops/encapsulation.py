class bank:
	def __init__(self,name:str,balance:int):
		self.name:str=name
		self.__balance:int=balance
	def deposit(self,amount:int):
		if amount<0:
			print("Invalid amount")
		else:
			self.__balance += amount
	def get_balance(self):
		return self.__balance	


acc=bank("Rohit",1000)
acc.deposit(2000)
print(acc.get_balance())
acc.deposit(300)
print(acc.get_balance())
						