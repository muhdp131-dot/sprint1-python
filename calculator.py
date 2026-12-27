n1=float(input("enter a number"))
o =input("pls enter an operator(+,-,*,/): ")
n2=float(input("enter a another number"))


if o == "+":
    result = n1+n2
    print(f"Result:{result}")

elif o == "-":
    result =n1-n2
    print(f"Result:{result}")

elif o =="*":
    result = n1*n2
    print(f"Result:{result}")

elif o == "/":
    result=n1/n2
    print(f"Result:{result}")

else:
    print("your operator is wrong")

