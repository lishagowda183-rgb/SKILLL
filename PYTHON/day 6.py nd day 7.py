# Program 1 – Student information dictionary 
student_info = {
    "Name": "John Doe",
    "Age": 20,
    "Branch": "Computer Science",
    "Marks": 85
}
for key, value in student_info.items():
    print(f"{key}: {value}")

# Program 2 – Dictionary operations
employee = {
    "Name": "Alice",
    "Age": 30,
    "Department": "HR"
}
employee["Salary"] = 50000  # Add a new key
employee["Age"] = 31  # Update an existing value
del employee["Department"]  # Delete a key
print("Remaining employee information:")
for key, value in employee.items():
    print(f"{key}: {value}")

# Program 3 – Word counter
setence = input("Enter a sentence: ")
word_count = {}
for word in setence.split():
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1
print("Word counts:")
for word, count in word_count.items():
    print(f"{word}: {count}")


#Program 4 – Remove duplicates using a set

numbers = [1, 2, 2, 3, 4, 4, 5]
seen = set()
for num in numbers:
    seen.add(num)
print("Unique numbers:", seen)

# Program 5 – Character frequency counter

str = "banana"
char_count = {}
for char in str:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1
print("Character counts:")
for char, count in char_count.items():
    print(f"{char}: {count}")

# Program 6 – Phone book
phone_book = {}
add=input("Do you want to add a contact? (yes/no): ")
if add.lower() == "yes":
    name = input("Enter contact name: ")
    number = input("Enter contact number: ")
    phone_book[name] = number
search=input("Do you want to search for a contact? (yes/no): ")
if search.lower() == "yes":
    name = input("Enter contact name to search: ")
    if name in phone_book:
        print(f"{name}: {phone_book[name]}")
    else:
        print("Contact not found.")
update=input("Do you want to update a contact number? (yes/no): ")
if update.lower() == "yes":
    name = input("Enter contact name to update: ")
    if name in phone_book:
        number = input("Enter new contact number: ")
        phone_book[name] = number
        print(f"{name}'s number updated to {number}.")
    else:
        print("Contact not found.")
delete=input("Do you want to delete a contact? (yes/no): ")
if delete.lower() == "yes":
    name = input("Enter contact name to delete: ")
    if name in phone_book:
        del phone_book[name]
        print(f"{name} has been deleted from the phone book.")
    else:
        print("Contact not found.")
print("All contacts in the phone book:")
for name, number in phone_book.items():
    print(f"{name}: {number}")

# Program 7 – Common elements

a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]
print(a&b)


# Program 8 – Find unique words
sentence1 = input("Enter the first sentence: ")
sentence2 = input("Enter the second sentence: ")
words1 = set(sentence1.split())
words2 = set(sentence2.split())
common_words = words1.intersection(words2)
unique_to_first = words1.difference(words2)
unique_to_second = words2.difference(words1)
print("Words that appear in both sentences:", common_words)
print("Words that appear only in the first sentence:", unique_to_first)
print("Words that appear only in the second sentence:", unique_to_second)



# Program 9 – Group anagrams

words = ["eat", "tea", "tan", "ate", "nat", "bat"]
def group_anagrams(words):
    anagrams = {}
    for word in words:
        sorted_word = ''.join(sorted(word))
        if sorted_word in anagrams:
            anagrams[sorted_word].append(word)
        else:
            anagrams[sorted_word] = [word]
    return list(anagrams.values())



# Program 10 – Student marks management
dict_marks = {}
a1 = input("Enter name of student 1: ")
a2 = input("Enter name of student 2: ")
a3 = input("Enter name of student 3: ")
a4 = input("Enter name of student 4: ")
a5 = input("Enter name of student 5: ")
m1 = int(input(f"Enter marks of {a1}: "))
m2 = int(input(f"Enter marks of {a2}: "))
m3 = int(input(f"Enter marks of {a3}: "))
m4 = int(input(f"Enter marks of {a4}: "))
m5 = int(input(f"Enter marks of {a5}: "))
dict_marks[a1] = m1
dict_marks[a2] = m2
dict_marks[a3] = m3
dict_marks[a4] = m4
dict_marks[a5] = m5
for name, marks in dict_marks.items():
    print(f"{name}: {marks}")
    max_marks = max(dict_marks.values())
    min_marks = min(dict_marks.values())
    avg_marks = sum(dict_marks.values()) / len(dict_marks)
    scored_above_75 = [name for name, marks in dict_marks.items() if marks > 75]
print("Highest marks:", max_marks)
print("Lowest marks:", min_marks)
print("Average marks:", avg_marks)
print("Students who scored above 75:", scored_above_75)


# Program 11 – Set algebra calculator
set1 = {1, 3, 4, 5, 6}
set2 = {4, 5, 6, 7, 8}
print("Union:", set1.union(set2))
print("Intersection:", set1.intersection(set2))
print("Difference (A - B):", set1.difference(set2))
print("Difference (B - A):", set2.difference(set1))
print("Symmetric difference:", set1.symmetric_difference(set2))

# Program 12 – Inventory management
inventory = {    "Laptop": 10,    "Mouse": 25,    "Keyboard": 15}
new_product = input("Enter the name of the new product: ")
quantity_update = int(input(f"Enter the quantity of {new_product}: "))
remove_product = input("Enter the name of the product to remove: ")
search_product = input("Enter the name of the product to search: ")
print("Total stock quantity:", sum(inventory.values()))


# day 7 (week1 revision)