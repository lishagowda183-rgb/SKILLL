#LIST
#1. Number classification
number = int(input("enter a number : "))
if number > 0:
    print("positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

# Find the largest of three numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
largest = a
if b > largest:
    largest = b
if c > largest:
    largest = c
print("Largest number:", largest)

# Grade calculator
marks = int(input("Enter the marks:"))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 35:
    print("Grade D")
else:
    print("Fail")

# Sum of numbers
n = int(input("Enter n: "))
total = 0
for num in range(1, n + 1):
    total += num
print("Sum:", total)


#Multiplication table
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

#countdown
i = 10
while i >= 1:
    print(i)
    i-=1
print("Blast off!")  

#Program 7 – FizzBuzz (1 to 50)
for i in range(1,51):
    if i%3==0 and i%5==0:
       print("FIZZBUZZ")
    elif i%3==0:
        print("FIZZ")
    elif i%5==0:
        print("BUZZ")
    else:
        print(i)

#write a Python program that asks the user for a number and checks whether it is prime.
num = int(input("Enter a number: "))
if num <= 1:
    print("Not Prime")
else:
    for i in range(2, num):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")

#number guessing
secret_number = 27
while True:
    guess = int(input("Guess the number: "))
    if guess > secret_number:
        print("Too high")
    elif guess < secret_number:
        print("Too low")
    else:
        print("Correct guess!")
        break

#Star and number patterns
#Pattern A – Increasing stars
for i in range(1, 6):
    for j in range(i):
        print("*", end="")
    print()

#Pattern B – Increasing numbers
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()

#Pattern C – Decreasing stars
for i in range(5, 0, -1):
    for j in range(i):
        print("*", end="")
    print()
