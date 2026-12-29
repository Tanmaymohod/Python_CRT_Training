arr ={} # {1:1,'1':2 then 1 key par ke value ko +1 so 2 to {1:2,'1':2}}
arr[1] = 1
arr['1'] = 2
arr[1]+= 1
print(arr)
sum = 0
for k in arr:
    sum +=arr[k]
print(sum)