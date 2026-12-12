"""

#q2
marks = 20

if marks >=90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 60:
    grade = "D"
elif marks >=50:
    grade = "Pass"
else: grade = "Fail"

print(f"Marks: {marks} Grade: {grade}")

#3
#Multiplication of 3 table using for loop
word = int(input("enter a number"))
for x in range(1,13):
    print(f" 3x{x} = {3*x*word}")

#q5 
numbers = [88, 72, 95, 72, 61, 88, 83, 95,50]

unique = []

for number in numbers:
    if number not in unique:
        unique.append(number)

# Find total, highest and lowest
total = 0
highest = unique[0]
lowest = unique[0]
passing = 0

for number in unique:
    total += number

    if number > highest:
        highest = number

    if number < lowest:
        lowest = number
    if number >= 60:
        passing +=1
    

average = total / len(unique)


sorted_numbers = sorted(unique)
second_highest = sorted_numbers[-2]

print(f"Unique values: {unique}")
print(f"Total: {total}")
print(f"Average: {average:.1f}")
print(f"Highest: {highest}")
print(f"Lowest: {lowest}")
print(f"Second highest: {second_highest}")
print(f"number of students passing{passing}")



#q8

python_students = {"Aman", "Rahul", "Sara", "Priya"}
both = {"Aman", "Priya", "Arjun"}
sql_students = {"Rahul", "Priya", "Arjun", "Neha"}
print(f"python students{python_students}")
print(f"student doing both {both}")
print(f"sql students {sql_students}")

#q6
student = {
    "name": "jassim",
    "age": 16,
    "course": "python,statistics and sql"   
}
print(student)
print(student["name"])

subjects = ["python marks", "statistics marks", "sql marks"]
marks_maths = [88, 98, 45, 87]

for name, score in zip(subjects, marks_maths):
    grade = "A" if score >=90 else "B" if score >=50 else "fail"
    print(f"{name} {score} Grade: {grade}")
"""

# Assessment : 3

n=10
for i in range(1,6):
 spaces = 6-i
stars = 2*i-1
print(" " * spaces + "*" * stars)

num = int(input("enter a number"))
space = ""
for i in range(1,num+1):
    print("*"*i)

#q2


    
#q3

user_string = input("Enter a sentence: ")


vowels = "aeiouAEIOU"
vowel_count = 0

for i in user_string:
    if i in vowels:
        vowel_count += 1  

print(f"Number of vowels: {vowel_count}")


#4

numbers = [12, 3, 4, 6, 7, 8, 9,]

evenList = []
oddList = []

for num in numbers:
    if num % 2 == 0:
        evenList.append(num)
    else:
        oddList.append(num)

print(evenList)
print(oddList)

#q5

numbers = [15, 42, 7, 89, 23, 64, 89, 11]
largest_num = numbers[0]
print(numbers)

for num in numbers:

    if num > largest_num:
        largest_num = num

print("The biggest number is:", largest_num)

#q6
print("Welcome to the Password Strength checker")

password = input("Enter your password")
score = 0


if len(password) >= 12:
    score += 2
elif len(password) >=8:
    score += 1

    

if any(cap.isupper() for cap in password):  #any() is a inbuilt function that helps us check if atleast one uppercase is found in the password
    score += 2
    print("Uppercase found")                
else:
    print("Uppercase not found")
 

if any(digit.isdigit() for digit in password):
    print("digit found")
    score += 2
else:
    print("digit not found")
         

if any(low.islower() for low in password):
    print("lowercase found")
    score += 2
else:
    print("lowercase not found")
    
special_characters = "!@#$%^&*()-_=+[]{}|;:',.<>?/~`¬~"

if any(cap in special_characters for cap in password):
    score += 2
    print("Special character found")
else:
    print("Special charcter not found")
        

if score >=9:
    print("password stength strong")
elif score >=8:
    print("password strength medium")
else:
    print("invalid")
    
#q7

registered = {"asha", "rahul", "john", "meera", "ali", "sara"}
attended = {"asha", "john", "meera", "ali"}


num_registered = len(registered)
num_attended = len(attended)
did_not_attend = registered - attended
attendance_percentage = (num_attended / num_registered) * 100


print(f"Number of registered participants: {num_registered}")
print(f"Number of attendees: {num_attended}")
print(f"Registered but did not attend: {did_not_attend}")
print(f"Attendance percentage: {attendance_percentage:.2f}%")

#q8


menu = { #setting up dictionary
    "Laptop": 45000,
    "Headphones": 2500,
    "Mouse": 1200,
    "Keyboard": 3000
}
print(menu)

total = 0
shopping = True
cart = []

while shopping:
    choice = input("enter your choice of product (type 'exit') ") # user input
    if choice == "exit":
        shopping = False
    elif choice in menu:
        price = menu[choice]
        total = total + price
        cart.append(choice)
    else:
        print("not found")

print(f"subtotal [{total}] ")

if total >= 30000:
    discount = total * 0.10
    total -=discount
    print(f"10% applied ")   
elif total >= 10000:
    discount = total * 0.05
    total -=discount
    print(f"5% applied")
else:
    print("no dicount added")
    
             
print(f"your {cart} total is final amount{total}") 
 


