class Node:
    def __init__(self, data):
        self.data = data
        self.next = None  # Use None instead of null

head = None
temp = None

n = int(input("Enter number of nodes: "))

for i in range(n):
    data = int(input("Enter data: "))
    new_Node = Node(data)  # Correct class name

    if head is None:
        head = new_Node
        temp = head
    else:
        temp.next = new_Node
        temp = new_Node

key = int(input("Enter element to search: "))
temp = head
pos = 1
found = False

while temp is not None:  # Use None instead of null
    if temp.data == key:
        print("Element found at position", pos)
        found = True
        break
    temp = temp.next
    pos += 1

if not found:  # Add colon
    print("Element not found")
