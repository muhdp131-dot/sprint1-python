raw_name = input("enter your name: ")
clean_name = raw_name.strip().title()

print("\nenter your three daily tasks with ,(eg: code, reading, boring): ")
raw_tasks = input("Tasks: ")

tasks_list = raw_tasks.split(",")

t1 = tasks_list[0].strip().capitalize()
t2 = tasks_list[1].strip().capitalize()
t3 = tasks_list[2].strip().capitalize()

print("\n"+"="*35)
print(f'daily tasks of {clean_name}')
print('='*35)
print(f'1.[] {t1}')
print(f'2.[] {t2}')
print(f'3.[] {t3}')
print('='*35)

