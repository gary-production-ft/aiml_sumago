#TASK 1 ft 9/12/26
from itertools import count

'''str ="gary"
strinput = input("Enter a string: ")
print(strinput)
print(strinput.lower())
print(strinput.upper())
print(strinput[0])
print(strinput[-1])
length = len(strinput)
print("Length of the string:", length)'''


#task 2 ft 9/12/26
'''text = "Gary Productions!"
count = 0
for char in text:
    count += 1
print(count)'''

#task 3 ft 9/12/26
'''str3 = "sumago ft gary productions"

vowels = 0
consonants = 0
digits = 0
spaces = 0
special = 0

for ch in text:
    if ch in "aeiouAEIOU":
        vowels += 1
    elif ('a' <= ch <= 'z') or ('A' <= ch <= 'Z'):
        consonants += 1
    elif '0' <= ch <= '9':
        digits += 1
    elif ch == ' ':
        spaces += 1
    else:
        special += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)
print("Special Characters:", special)'''


#task 4 ft 9/12/26
'''str4 = input("Enter a string: ")
reversed = str4[::-1]
print("reversed string ", reversed)'''


#task 5 ft 9/12/26
#str5 = input("Enter a string: ")

'''print("first character:", str5[0])
print("last character:", str5[-1])

if str5[0] == str5[-1]:
    print("first and last character are same !")
else:
    print("first and last character are not same !")'''


#task 6 ft 9/12/26

'''str6 = input("Enter a string: ")
str61 = input("Enter a character to count the occurances :")
count = 0
for char in str6:
    if char == str61 :
        count += 1


print("The character occurs", count, "times in the string.")'''

#task 7 ft 9/12/26
'''str7 = input("Enter a string: ")
str71 = input("Enter a character to find the location:")

if str71 in str7:
    index = str7.index(str71)
    print("The character is found at index:", index)'''

#task 8 ft 9/12/26
"""str8 = input("Enter a string: ")
str81 = input("Enter the old word : ")
str82 = input("Enter the new word : ")
new_string = str8.replace(str81, str82)"""

#task 9 ft 9/12/26
str9 = input("Enter a string to remove space form the string:")
str9 = str9.replace(" ", "")
print("String after removing spaces:", str9)

#task 10 ft 9/12/26
sentence = input("Enter sentence: ")
result = " ".join(sentence.split())
print(result)

#task 11 ft 9/12/26
print("Task 11 - 10/12/2026")
sentence = input("Enter sentence: ")
words = sentence.split()
print("Number of words:", len(words))

#task 12 ft 9/12/26
sentence = input("Enter sentence: ")
words = sentence.split()
longest = words[0]

for word in words:
    if len(word) > len(longest):
        longest = word

print("Longest word:", longest)
print("Length:", len(longest))

