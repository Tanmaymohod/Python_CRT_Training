d = {}
d [(1,2,4)] = 8
d [(4,2,1)] = 10
d [(1,2)] = 12
sum = 0 
for k in d:
    sum += d[k]
print (sum)
print(d)

""" here all the key are tuple all unique so in sum all the value are sum 
but in dict print it is tuple so the key is in tuple """