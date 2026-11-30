size = 10
table = [-1] * size  # FIX: Correct initialization

# Read all keys in one line
keys_input = input("Enter keys separated by spaces: ").split()

# Convert to integers safely
try:
    keys = [int(k) for k in keys_input]
except ValueError:
    print("Invalid input. Please enter integers only.")
    exit()

# Insert each key using linear probing
for key in keys:
    index = key % size
    while table[index] != -1:
        index = (index + 1) % size
    table[index] = key

# Display hash table
print("Hash table:")
for i in range(size):
    print(i, table[i])