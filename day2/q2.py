"""
name = "tanmaymohod"
for i in name : # i = 0
    print(i,end="")
"""

name = 'tanmaymohod'
dup =''
for i in name :
    if i not in dup:
        dup += i
print(dup)


dup =''
n = len(name)
for i in range(n-1,-1,-1):
    dup += name[i]
print(dup)


#palindrom
if dup == name :
    print("Palindrom")
else:
    print("Not Palindrom")

name = 'madam'
print("new name:", name)
if name == name[::-1]:
    print("Palindrom")
else:
    print("Not palindrom")

#Vowel 

v = 0
c = 0
for i in name:
    if i == ('a' or 'A' or 'e' or 'E' or 'i' or 'I' or 'o' or 'O' or 'u' or 'U'):
        v += 1
    else:
        c +=1

print("vowels : ", v , ' Consonent', c)

v = 0
c = 0
data = 'aioue' # data = ['a','i','o','e','u']
name = name.lower()
for i in name:
    if i in data:
        v += 1
    else:
        c +=1

print("vowels : ", v , ' Consonent', c)


