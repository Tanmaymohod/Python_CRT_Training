a = [1,2,3,4]
b =[]
add = 1
for i in a:
    for j in a:
        if i == j:
            pass
        else:
            add = add * i

    b.append(add)
    add =1
print(b)

# expected output [24,12,8,6]