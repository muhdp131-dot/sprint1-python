tasks = []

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
		new_task =  input("Enter a Task : ").strip()
		if new_task == "":
			print("Error :Task Cannot be empty")
		else:
			tasks.append(new_task)
			print(f"{new_task} successfolly added(total tasks = {len(tasks)})")

	elif choice == "2":
		if not tasks:
			print("No Tasks yet, Add one first")
		else:
			print('\nYour Tasks : ')
			for index, task in enumerate(tasks, start=1):
				print(f"{index}. {task}")
	elif choice == "3":
		print("GoodBye!,Keep your strike Everyday")
		break

	else:
		print(f"You Entered {choice} is invalid choice,Enter 1,2, or 3")
 
