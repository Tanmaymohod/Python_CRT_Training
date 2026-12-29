"""A = [1,0,2,3,4,0,5,6,7]
B = []
C = []

for i in A:
    if i > 0:
        B.append(i)
    elif i == 0:
        C.append(i)

D = B.append(C)
print(D)
"""

A = [0,1,0,3,12]
for i in A:
    if i ==0:
        A.remove(i)
        A.append(i)

print(A)