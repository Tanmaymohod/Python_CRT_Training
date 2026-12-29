v = 'aeiou'
w = input('enter string')
w = w.lower()
found = []
for i in w:
    if i in v:
        if i not in found:
            found.append(i)
print ("Found Vowels", found)
print("Unique Vowels",len(found), "from the given word", w)