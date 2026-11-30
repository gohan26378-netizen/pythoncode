values = []
priorities = []

while True:
    print("\n1. insert")
    print("2. delete lowest priority")
    print("3. display")
    print("4. exit")

    choice = int(input("enter your choice: "))

    if choice == 1:
        val = int(input("enter the value: "))
        priority = int(input("enter the priority: "))
        i = 0
        while i < len(priorities) and priorities[i] >= priority:
            i += 1
        values.insert(i, val)       # fixed: values list instead of value variable
        priorities.insert(i, priority)
        print("element inserted")

    elif choice == 2:
        if len(values) == 0:        # fixed: values instead of value
            print("the queue is empty")
        else:
            print("delete element", values.pop())  # fixed: values instead of value
            priorities.pop()

    elif choice == 3:
        if len(values) == 0:        # fixed: values instead of value
            print("the queue is empty")
        else:
            for i in range(len(values)):
                print(values[i], "\t", priorities[i])

    elif choice == 4:
        print("exiting")
        break

    else:
        print("invalid choice")
