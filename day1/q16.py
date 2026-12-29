d = {}
d[1] =1
d['1']=2
d[1.0]=4
print(d)

sum = 0
for k in d:
    sum +=d[k]
print (sum)
""""here it takes float 1.0as 1 so key 1 value change from 1 to 4 hence o/p 6"""

d = {}
d[1] =1
d['1']=2
d[1.1]=4
print(d)

sum = 0
for k in d:
    sum +=d[k]
print (sum)