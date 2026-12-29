fruit = {}
def addone(index):
    if index in fruit:
        fruit[index] +=1
    else:
        fruit[index] = 1
addone('Apple')
addone('Banana')
addone('apple')
print(len(fruit))


"""here the 3 times function is called and always the function check if pass value is 
prsent in the fruits dictionar hence non is there so the 
each element pass is gone to else and stored with value 1 hence 3 entered the len is 3"""