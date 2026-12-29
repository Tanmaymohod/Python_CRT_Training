str = input("Enter the String")
data = 'abcdefghijklmnopqrstuvwxyz0123456789,.'
clean = ''
count = 0
outlier = []
str = str.lower()
for i in str:
    if i in data:
        clean += i
    else:
        outlier += i
        count += 1
print("Outliers are ", outlier , "total Outliers are " , count)
print(clean)