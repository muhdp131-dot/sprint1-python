operator =input("enter an operator from it(+,-,* and /) : ").strip()
if operator != "+" and operator != "-" and operator != "*" and operator != "/":
	print("Error : Invalid operator pls enter (+,-,* or /)")
else:
	num1 = float(input("enter num1 : "))
	num2 = float(input("enter num2 : "))

	if operator == "+":
		result = num1 + num2
		print (f"Result : {num1} + {num2} = {result}")
	elif operator == "-":
		result = num1 - num2 
		print (f"Result : {num1} - {num2} = {result}")
	elif operator == "*":
		result = num1 * num2 
		print (f"Result : {num1} * {num2} = {result}")
	else:
		if num2 == 0:
			print("Error:cannot divided by zero")
		else:
			result = num1 / num2 
			print (f"Result : {num1} / {num2} = {result}")
# 
# n1=float(input("enter a number"))
# o =input("pls enter an operator(+,-,*,/): ")
# n2=float(input("enter a another number"))
# 
# 
# if o == "+":
#     result = n1+n2
#     print(f"Result:{result}")
# 
# elif o == "-":
#     result =n1-n2
#     print(f"Result:{result}")
# 
# elif o =="*":
#     result = n1*n2
#     print(f"Result:{result}")
# 
# elif o == "/":
#     result=n1/n2
#     print(f"Result:{result}")
# 
# else:
#     print("your operator is wrong")
# 
