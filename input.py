name,age = input("Enter your name and age separated by a comma: ").split(",")
print("Name:", name)
print("Age:", age)

#arithmetic operations
x = int(input("Enter first number: "))  
y = int(input("Enter second number: "))

print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Modulus:", x % y)
print("Exponentiation:", x ** y)
print("Floor Division:", x // y)

#sqaure and cube calculator
a = int(input("Enter first number for comparison: "))
print("Square of", a, "is", a ** 2)
print("Cube of", a, "is", a ** 3)

#even or odd 
int_num = int(input("Enter a number to check if it is even or odd: "))
if int_num % 2 == 0:
    print(int_num, "is an even number.")        
else:
    print(int_num, "is an odd number.") 


#student grade calculator
math_score = float(input("Enter the math score: "))
if math_score >= 90:        
    print("Grade: A")       
elif math_score >= 80:
    print("Grade: B")
elif math_score >= 70:
    print("Grade: C")
elif math_score >= 60:
    print("Grade: D")
else:
    print("Grade: F")

#time conversion
total_seconds = int(input("Enter total seconds: "))
hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
total_seconds = total_seconds % 60
print("Time: {} hours, {} minutes, {} seconds".format(hours, minutes, total_seconds))


#logical operations
print("Logical Operations:")
a = True    
b = False
print("AND:", a and b)
print("OR:", a or b)
print("NOT:", not a)

#equal or different 
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
if x == y:
    print("The numbers are equal.")
else:
    print("The numbers are different.")


#voting age checker
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote yet.")


#greater number finder            
int_num1 = int(input("Enter first number: "))
int_num2 = int(input("Enter second number: "))      

if int_num1 > int_num2: 
    print(int_num1, "is greater than", int_num2)
    print("The difference is:", int_num1 - int_num2)        
else: 
    print("", int_num2, "is greater than", int_num1)
    print("The difference is:", int_num2 - int_num1)       


#passing marks checker
marks = float(input("Enter your marks: "))
if marks >= 40:
    print("Congratulations! You have passed.")
else:
    print("Sorry, you have failed. Better luck next time.") 


#budget checker
budget = float(input("Enter your budget: "))
if budget >= 1000: 
    print("Within your budget : True")
else:
    print("Within your budget : False")

#number range check 
num = int(input("Enter a number: "))
if num >= 1 and num <= 100:
    print("The number is within the range of 1 to 100.")
else:
    print("The number is not within the range of 1 to 100.")

#voting eligibility checker

age = int(input("Enter age: "))
is_citizen = input("Citizenship eligibility (True/False): ") == "True"
eligible = age >= 18 and is_citizen
print("Eligible:", eligible)


#pass both subjects chek
maths = int(input("Enter Mathematics marks: "))
science = int(input("Enter Science marks: "))
passed = maths >= 35 and science >= 35
print("Passed both subjects:", passed)


#discount eligibility checker
amount = int(input("Purchase amount: "))
premium = input("Premium member (True/False): ") == "True"
discount = premium or amount > 5000
print("Discount eligible:", discount)


#boolean not 
value = False
print("Original:", value)
print("After not:", not value)

#increase value by +=
num = 100
num += 50
print("Updated value:", num)

#bank balance -=
balance = 5000
withdrawal = int(input("Withdrawal amount: "))
balance -= withdrawal

print("Remaining balance:", balance)

#multipy using assignment(*=)
num = 5
num *= 4
print("Updated value:", num)

#floor division assignemnt(//=)
num = 100
num //= 3
print("Updated value:", num)

#square using the assignment operator(**=)
num = 7
num **= 2
print("Updated value:", num)

#language list search (in)
languages = ["Java", "Python", "C++", "JavaScript"]
result = "Python" in languages
print("Python is present:", result)

#character search 
word = input("Enter a word: ")
char = input("Enter a character: ")
result = char in word
print("Character found:", result)

#attendance check 
students = ["Asha", "Rahul", "Meena"]
name = input("Enter student name: ")
result = name in students
print("Student is present:", result)

#discrtionary key check 
student = {
    "name": "Amit",
    "age": 20,
    "course": "Python"
}
key = input("Search key: ")
result = key in student
print("Key exists:", result)

#Same List Object (is)
a = [1, 2, 3]
b = a
print("a is b:", a is b)

#Equality vs Identity
a = [1, 2, 3]
b = [1, 2, 3]
print("a == b:", a == b)
print("a is b:", a is b)
print("Explanation: Values are equal, but lists are separate objects.")

#Bitwise AND, OR and XOR
a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))
print("AND:", a & b)
print("OR:", a | b)
print("XOR:", a ^ b)

#Bit Shifting
num = int(input("Enter an integer: "))
print("Left shift by 2:", num << 2)
print("Right shift by 2:", num >> 2)

#Even or Odd Using Bitwise AND
n = int(input("Enter an integer: "))
result = n & 1
print("n & 1 =", result)
if result == 0:
    print(n, "is even")
else:
    print(n, "is odd")


 