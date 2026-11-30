n=int(input("enter numberof elements"))
arr=list(map(int,input("enter the elements of the list").split()))
for i in range(n-1):
    min_index = i
    for j in range(i+1,n):
      if arr[j] < arr[min_index]:
        min_index=j
    arr[i],arr[min_index]=arr[min_index],arr[i]
        
    print("Pass", i+1,arr)
print("sorted array",arr)