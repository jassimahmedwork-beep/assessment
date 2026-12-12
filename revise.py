#qs.1
number = int(input("enter a number"))

if number > 0: # number greater than zero
    print ("positve")
elif number < 0: # number less than zero
    print("negative")
else:
    print("zero")

if number % 2 ==0: # % gives remainder 
    print("even")
else:
    print("odd")

#Qs.2 
marks = int(input("enter your marks"))

if marks >= 90:
    print("A")
elif marks >= 80:
    print("B")
elif marks >= 70:
    print("C")
elif marks >=50:
    print("D")
else:
    print("F")

if marks >= 50:
    print("passed")
else:
    print("failed")
    
#Qs.3

num = 7
for i in range(1,11): # for loop and i variable in the range of numbers from 1 to 11
    print(number,"x",i,"=",number*i)
    

marks = [78, 45, 92, 67, 88, 55, 91, 34, 76, 84]

len(marks)

total = sum(marks) #built in function sum max min Len:counts the number of values in a list
highest = max(marks)
lowest = min(marks)
average = total / len(marks)

count = 0
for mark in marks:
    if mark >=60:
        count +=1

#6        
student = {
    "Name": "Jassim",
    "Age": 15,
    "Course": "Computer Science",
    "Python": 80,
    "Statistics": 75,
    "SQL": 85
}

print("Name:", student["Name"])
print("Age:", student["Age"])
print("Course:" , student["Course"])

total = student["Python"] + student["Statistics"] + student["SQL"]
average = total / 3

print("Total marks:", total)
print("Average marks:", average)

if average >= 60:
    print("Pass")
else:
    print("Fail")
    
#7 dictionary
data = ["Python", "SQL", "Python", "ML", "SQL", "Python", "Pandas"]

frequency = {} #dictionary list

for item in data: #for loop item in data
    if item in frequency: # if item in frequency them add +1
        frequency[item] += 1
    else:
        frequency[item] = 1

for item in frequency:
    print(item, ":", frequency[item])


number = 10
while number >=1:
    print(number)
    number -=1



