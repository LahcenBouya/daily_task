tasks = input("Enter your tasks for today separated by comma : ").split(", ")
done_tasks = []
ongoing_tasks = []

for task in tasks:
    print("\n",task)
    finished_task = input(f"did you finished {task} already: ").lower()
    if finished_task == "yes" :
        done_tasks.append(task)
        print("nice job")
    else:
        ongoing_tasks.append(task)
        print("try not to put it off")
    print("---------------------")

see_progress = input("do you want see your progress today (yes, no)?: ").lower()
if see_progress == "yes":
    print("*********done tasks***************")
    print(done_tasks)
    print("*********ongoing tasks***************")
    print(ongoing_tasks)
else:
    print("thanks for using our app")