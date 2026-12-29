"""a1 = set(input())
a2 = set(input())
a3 = a1.intersection(a2)
print(a3)"""

A = [1,2,2,1]
B = [2,2]
C =[]
for i in B:
    if i in A and i not in C:
        C.append(i)
print(C)