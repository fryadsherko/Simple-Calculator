num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))

print(" / , * , + , - ")
sign = input("Select: ")

def add():
	return num1+num2

def mul():
	return num1*num2

def div():
	return num1/num2

def sub():
	return num1-num2

if sign == "+" :
	print(add())
elif sign == "*" :
	print(mul())
elif sign == "/" :
	print(div())
elif sign == "-" :
	Print(sub())
else:
	print("Try Again")