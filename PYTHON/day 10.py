# COMPHREHENSION AND GENERATIONS
#Create a list of squares of numbers from 1 to 10 using list comprehension.
squares = [x**2 for x in range(1, 11)]
print("Squares using list comprehension:", squares)

#Extract even numbers
numbers = [10, 15, 20, 25, 30, 35, 40]
even=[num for num in numbers if num % 2 == 0]
print("Even numbers:", even)

#Convert names to uppercase
names = ["alice", "bob", "charlie", "david"]
names_upper=[name.upper() for name in names]
print("Names in uppercase:", names_upper)

#Numbers divisible by 5
numbers = [10, 12, 15, 18, 20, 23, 25, 30]
div_5 = [x for x in numbers if x%5==0]
print("div_5 :", div_5)

#Dictionary comprehension
numbers = [1, 2, 3, 4, 5]
dict_n = {num: num**3 for num in numbers}
print(dict_n)

# Set comprehension
numbers = [1, 2, 2, 3, 3, 4, 4, 5]
set_1 = {num for num in numbers}
print("set_1 :" , set_1)

#Separate positive and negative numbers
numbers = [-5, 10, -2, 8, 0, -7, 15]
positive= [num for num in numbers if num>0]
negative=[num for num in numbers if num<0]
print("positive:",positive)
print("negative:",negative)

#Flatten a 2D matrix
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
result = [num for row in matrix for num in row]
print(result)

#Dictionary of student marks
names = ["Lisha", "Asha", "Ravi", "Kiran"]
marks = [90, 85, 75, 95]
dict_m = {name: mark for name, mark in zip(names, marks)}
print(dict_m)

#multiplication
result = [[i*j for j in range(1, 6)] for i in range(1, 6)]
print(result)

#Generator expression
nums = [1, 2, 3, 4, 5]
square = (num ** 2 for num in nums)
print(list(square))

#Student result analyzer
students = {
    "Lisha": 90,
    "Asha": 45,
    "Ravi": 75,
    "Kiran": 35,
    "Priya": 85
}
stud_50 = {name: marks for name, marks in students.items() if marks >= 50}
print("Students scoring 50 or above:", stud_50)
updated_students = {name: marks + 5 for name, marks in stud_50.items()}
sorted_students = dict(sorted(updated_students.items(), key=lambda item: item[1], reverse=True))
print("Updated students sorted by marks:", sorted_students)
