#Print numbers from 1 to 10 using recursion
def print_numbers(n):
    if n > 10:
        return
    print(n)
    print_numbers(n + 1)
print_numbers(1)
# 10 to 1
def countdown(n):
    if n < 1:
        return
    print(n)
    countdown(n - 1)
countdown(10)
print_numbers(10)
#Factorial of a number using recursion.
def fact(n):
    if n ==1:
        return 1
    return n * fact(n - 1)
print(fact(5))

#Find the sum of numbers from 1 to n using recursion.
def total(n):
    if n == 0:
        return 0
    return n + total(n - 1)
print(total(5))

#Power of a number
def power(base, exponent):
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)
print(power(2, 3))

#. Reverse a string
def reverse_string(text):
    if len(text) == 0:
        return ""
    return reverse_string(text[1:]) + text[0]
print(reverse_string("Python"))

#Fibonacci number
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)
print(fibonacci(6))

#Sum of digits of a number
def digit_sum(n):
    if n == 0:
        return 0
    return (n % 10) + digit_sum(n // 10)
print(digit_sum(1234))

#Check palindrome using recursion
def palindrome(text):
    if len(text) <= 1:
        return True
    if text[0] != text[-1]:
        return False
    return palindrome(text[1:-1])
print(palindrome("madam"))

#GCD of two numbers using recursion
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)
print(gcd(24, 18))