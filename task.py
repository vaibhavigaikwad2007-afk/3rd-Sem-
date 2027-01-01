def task():
    tasks = []
    print("----Welcome To Task Management")
    total_task = int(input("Enter the number of task to do:"))
    for i in range(1,total_task+1): #for use kiya kyuki task multiple ho sakte sab ke input lene se achaa loop lagaya
        task_name = input(f"enter your task {i}:")
        tasks.append(task_name)
    print(f"todays tasks are {tasks}")

    while True:
        operation = int(input("Enter 1 for ADD\n2 for UPDATE\n3 for DELETE"))
        if operation == 1:
            add_task = input("enter task to add")#jo task add karna hai vo input se liya aur append se add kar diya
            tasks.append(add_task)
            print(f"your task is added {add_task}")
        elif operation == 2:
            up_task = input("enter task which want to update")#isme update karna hai up_task me task jo nikal hai dala
            if up_task in tasks:                              #fir check kiya ki task hai ki nhi task me 
                updated_task = input("enter your task:")      # fir update_task me jo dalna hai task vo dala
                nn = tasks.index(up_task)                      #ek nn variable me jo task nikalna hai uska index dala
                tasks[nn] = updated_task                    #vo index updated wale ko de diya
                print(f"your updated task is {updated_task}")
        elif operation == 3:
            del_task = input("enter task to delete")
            if del_task in tasks:
                oo = tasks.index(del_task)
                pop[oo]
                print(f"your task is deleted")
        else:
            print("invalid operations!")

    print(f"Your Final Task List is {tasks}")

task()

