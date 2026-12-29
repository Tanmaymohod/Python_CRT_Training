#WAP for change calculation with respect to Total amount
"""
amount = int(input("Please Enter The Amount For Withdrawl: "))
print("100 Notes = ",amount//100)
print("50 Notes = ",(amount % 100) // 50)
print("20 Notes = ",((amount % 100) % 50) //20)
print("10 Notes = ",(((amount % 100) % 50) % 20) // 10 )
print("5 Coin = ",((((amount % 100) % 50) % 20) % 10 ) // 5 )
print("2 Coin = ",(((((amount % 100) % 50) % 20) % 10 ) % 5 ) // 2 )
print("1 Coin = ",((((((amount % 100) % 50) % 20) % 10 ) % 5 ) % 2 ) // 1)
"""
"""
s = "Python is a High level programming Language"
print(s.lower())
print(s.upper())
print(s.swapcase())
print(s.title())
print(s.capitalize())
"""


str = input("Enter a Charachter : ")
lower = 'abcdefghijklmnopqrstuvwxyz'
upper = lower.upper()
digit = '0123456789'

for i in str:
    if i in lower:
        print("lowercase ",i)
    elif i in upper:
        print("uppercase ",i)
    elif i in digit:
        print("digit ",i)
    else:
        print("Special Character ",i)
