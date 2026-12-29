"""# WAP to return multipe value at a time
def arithmatic(val_1,val_2): #called function
    add = val_1 + val_2
    sub = val_1 - val_2
    mul = val_1 * val_2
    div = val_1 / val_2

    return add,sub,mul,div # it returns all the values through return 

val1 = int(input("Enter value 1 : "))
val2 = int(input("Enter value 2 : "))
arithmatic(val1,val2) #calling function it calls the calling function

print(arithmatic(val1,val2)) # it gives in tuple as it is immutable

res = arithmatic(val1,val2) # stores the tuple in res
print("Arithmatic Result : ", res)
"""

"""
How many types of arguments we pass in function?
1. keyword argument
2. positional argument
3. variable lenght argument / variable number of argument
4. default argument

1. Positional args
    def information(firstname,lastname):
        print(firstname)
        print(lastname)
    
    information('tanmay','mohod')

2. Keyword args
     def information(firstname,lastname):
            print(firstname)
            print(lastname)
    
    firstname = 'tanmay'
    lastname = 'mohod'
    information(firstname,lastname) #Keyword must be same of function variable and calling function variable

3. Default args
    def cityName(city): # it represent defualt argument if no args is passed
        print(city)

    cityName('Mumbai')
    cityName('Pune')
    cityName()

4. Variable Lenght argument / Variable number of argument
    def cityName(*name): # it accepts lenghts of argument
        print(name)
    
    cityName('pune','amravati','mumbai','nashik','nagpur','goa')


"""

# WAP to enter day name and check it is weekend or working day
"""
def day(day_of_week):
    weekend = ['saturday','sunday']
    if day_of_week in weekend:
        print(day_of_week , " It is a Weekend")
    else:
        print(day_of_week," It is a Working Day")

day_of_week = input("Enter Day of the Week : ").lower().strip()
day(day_of_week)
"""
