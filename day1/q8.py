def func(value,values):
    var = 1 
    values[0] = 44
t = 3 
v =[1,2,3]
func(t,v)
print(t,v[0])

"""here the value gets t but var unused
values gets v and it does not pass value but addresss so when we change value to 44 it changes v value at 0 from 1 to 44 and thats why when print t , v  
3 , v=44 at 0 in dex
"""