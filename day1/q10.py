def f(i,values = []):
    values.append(i)
    print(values)
    #return values
f(1)
f(2)
f(3)
# calling function 

""" here when func is called it pass value to i and then it is append to values list
then when we caall againg it has prvious value and add another later
so first 1 then 1 ,2 then 1,2,3"""