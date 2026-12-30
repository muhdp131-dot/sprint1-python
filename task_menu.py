while True:
	print("\n---DAILY TASK MENU---")
	print("1.Add Task")
	print("2.View Tasks")
	print("3.To Exit")
	print("-----------------------")

	choice = input("Enter Your Choice : ").strip()

	if choice == "":
		print("Error : Choice cannot be empty")
		continue

	if choice == "1":
		print(">>[Add Task] selected [Coming Soon tomarrow")
	elif choice == "2":
		print(">> [View Tasks] selected [coming tomarrow")
	elif choice == "3":
		print("GoodBye!,Keep your strike Everyday")
		break

	else:
		print(f"You Entered {choice} is invalid choice,Enter 1,2, or 3")
 
