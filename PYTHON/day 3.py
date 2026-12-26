# welcome
name = input("enter user name : ")
print(f"hello , {name}!!!")

#Find String Length
name = input("enter user name : ")
print(len(name))

#Uppercase and Lowercase
name = input("enter user string : ")
print(name.upper())
print(name.lower())

# Reverse a String
name = input("enter user name : ")
print(name[::-1])

# Count Vowels
words=input("Enter a word : ")
count=0
for word in words:
    if word in "aeiou":
        count+=1
    print(count)

# count consonants
words=input("Enter a word : ")
count=0
for word in words:
    if word not in "aeiou":
        count+=1
    print(count)

#Palindrome Checker
name = input("enter user name : ")
reverse = name[::-1]
if name == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")

#Count Words in a Sentence
sentence = input("Enter a sentence: ")
words = sentence.split()
print("Number of words in the sentence:", len(words))

# Character Frequency
sentence = input("Enter a sentence: ")
frequency = {}
for char in sentence:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1
print("Character frequency:", frequency)

#Remove Spaces
sentence = input("Enter a sentence: ")
no_spaces = sentence.replace(" ", "")
print("Sentence without spaces:", no_spaces)

#Replace a Character
sentence = input("Enter a sentence: ")
char_to_replace = input("Enter the character to replace: ")
new_char = input("Enter the new character: ")
modified_sentence = sentence.replace(char_to_replace, new_char)
print("Modified sentence:", modified_sentence)

# Anagram Checker
word1 = input("Enter the first word: ")
word2 = input("Enter the second word: ")
if sorted(word1) == sorted(word2):
    print("The words are anagrams.")
else:
    print("The words are not anagrams.")

#Find the Longest Word
sentence = input("Enter a sentence: ")
words = sentence.split()
longest_word = max(words, key=len)
print("The longest word is:", longest_word)
