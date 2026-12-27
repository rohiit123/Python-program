with open("hello1.txt","a") as file:
	file.write("10\n")
	file.write("20\n")
	file.write("30\n")
	file.write("40\n")
	file.write("15\n")
	file.write("05\n")
file.close()
file=open("hello1.txt","r")
oddFile=open("odd.txt","a")
evenFile=open("even.txt","a")

for line in file:
	num=int(line)
	if num%2==0:
		evenFile.write(f"{num}\n")
	else:
		oddFile.write(f"{num}\n")
file.close()
oddFile.close()
evenFile.close()

print("successful...!")			