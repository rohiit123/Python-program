class book:
	def __init__(self):
		self.bookNm=""
		self.bookAuthor=""
		self.bookPrice=0

	def inputData(self):
		self.bookNm=input("Enter book name:")
		self.bookAuthor=input("Enter author name:")
		self.bookPrice=int(input("Enter book Price:"))
	def writeTofile(self):
		fileBooks=open("Books.txt","a")
		fileBooks.write(self.bookNm+","+self.bookAuthor+","+str(self.bookPrice)+"\n")
		fileBooks.close()
	def print(self):
		print("bookName:",self.bookNm)
		print("bookAuthor:",self.bookAuthor)
		print("bookPrice:",self.bookPrice)

while True:
	print("1. Add book")
	print("2. Display")
	print("3. Exit")


	choice=int(input("Enter your choice:"))	
	if (choice==1):
		newBook=book()
		newBook.inputData()
		newBook.writeTofile()
	elif(choice==2):
		fileBookR=open("Books.txt")
		for line in fileBookR:
			lst=line.split(",")
			print(lst[0])
		fileBookR.close()
	else:
		exit()							