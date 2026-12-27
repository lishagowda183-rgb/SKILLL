# Program 1. Store and display numbers
a = int(input("Enter a :"))
b = int(input("Enter b :"))
c = int(input("Enter c :"))
d = int(input("Enter d :"))
e = int(input("Enter e :")) 
numbers = [a, b, c, d, e]
print("LIST" , numbers)


# Program 2. Find the sum and average
numbers = [2,4,5,67,6]
total = 0
for n in numbers:
    total += n
average = total / len(numbers)
print("Sum:", total)
print("Average:", average)


# Program 3. Find the largest and smallest elements
numbers = [10, 20, 5, 40, 30]
largest= numbers[0]
smallest= numbers[0]
for num in numbers:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num
print("Largest:", largest)
print("Smallest:", smallest)


#Program 4. Count even and odd numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_count = 0
odd_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print("Even numbers count:", even_count)
print("Odd numbers count:", odd_count)


#Program 5. Reverse a list
numbers = [1, 2, 3, 4, 5]
left = 0
right = len(numbers) - 1
while left < right:
    numbers[left], numbers[right] = numbers[right], numbers[left]
    left += 1
    right -= 1
print("Reversed list:", numbers)


# Program 6. Remove duplicates
numbers = [1, 2, 2, 3, 4, 4, 5]
seen = set()
for num in numbers:
    if num in seen:
        numbers.remove(num)
    else:
        seen.add(num)
print("List after removing duplicates:", numbers)

#Program 7. Rotate a list

numbers = [1, 2, 3, 4, 5]
for _ in range(2):  # Rotate right by 2 positions
    last_element = numbers.pop()  # Remove the last element
    numbers.insert(0, last_element)  # Insert it at the beginning
print("Rotated list:", numbers)


# Program 8. Separate positive and negative numbers
numbers = [10, -5, 20, -8, 0, 15]
positive_numbers = []
negative_numbers = []
zero_numbers = []
for num in numbers:
    if num > 0:
        positive_numbers.append(num)
    elif num < 0:
        negative_numbers.append(num)
    else:
        zero_numbers.append(num)
print("Positive numbers:", positive_numbers)
print("Negative numbers:", negative_numbers)
print("Zero numbers:", zero_numbers)


# Program 9. Second-largest element
numbers = [10, 20, 5, 40, 30]
largest = numbers[0]
second_largest = None
for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif second_largest is None or (num > second_largest and num != largest):
        second_largest = num
print("Second-largest distinct element:", second_largest)

# Program 10. Matrix addition

a = [    [1, 2],    [3, 4]]
b = [    [5, 6],    [7, 8]]
for i in range(len(a)):
    for j in range(len(a[0])):
        a[i][j] += b[i][j]
print("Resultant matrix after addition:")
for row in a:
    print(row)


# Program 11. Matrix transpose

matrix = [    [1, 2, 3],    [4, 5, 6]]
for i in range(len(matrix)):
    for j in range(i + 1, len(matrix[0])):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
print("Transposed matrix:")
for row in matrix:
    print(row)

#Program 12. List frequency counter

numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
frequency = {}
for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
print("Frequency of elements:")
for num, count in frequency.items():
    print(f"{num}: {count}")
print("Total unique elements:", len(frequency))


