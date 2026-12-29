arr = [1,2,3,4,5,6]
for i in range(1,6): #i = 2 at ind 1
    arr[i - 1]= arr[i] #1-1 = 0  so index 0 pe index 1 ki value i.e. 2
for i in range(0,6): 
    print(arr[i],end="") #start at 2 and continue but at index 5 val 6 then nothing so 6 repeates
