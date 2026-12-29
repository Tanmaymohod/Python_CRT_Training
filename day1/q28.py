"""
    Task  
    WAP to accept 3 paper marks and calcuate total_marks , percentage ,display 
    and check if percentage is greater then equal to 65 and gender is male so he is eligible else not eligible
    """




m1 = float(input("Maths Marks :"))
p = float(input("Physics Marks :"))
c = float(input("Chem Marks :"))
g = input("Gender M : male / F : Female")
total =m1+p+c
per = (total / 300)*100

print("Total Marks ", total)
print("Percentage", per)

if per >= 65 and g == ('m' or 'M'):
    print("eligible")
else:
    print("not eligible")