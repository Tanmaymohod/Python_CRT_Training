str1 = list(input("Enter a Word ").lower())
str2 = list(input("enter a word ").lower())
str = [str1,str2]

if len(str1) == len(str2):
    for i in str1:
        if i in str2:
            str2.remove(i)
        else:
            pass

    if len(str2) == 0:
        print("Both the strings are Anagram")
    else:
        print("Both the strings are not Anagram")
else:
    print("Both the strings are not Anagram")


# Chatgpt method

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

if sorted(str1) == sorted(str2):
    print("Anagrams")
else:
    print("Not Anagrams")


text = input("Enter a sentence: ")

alphabet = "abcdefghijklmnopqrstuvwxyz"

text = text.lower()

for char in alphabet:
    if char not in text:
        print("Not Pangram")
        
else:
    print("Pangram")