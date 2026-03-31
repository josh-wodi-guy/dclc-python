# Exercise 1

""" def accept_num(num1, num2):
    prod_num = num1 * num2
    if prod_num <= 1000:
        return prod_num
    else:
        return num1 + num2
print(accept_num(num1=int(input("Number 1: ")), num2=int(input("Number 2: "))))  """

# Exercise 2

""" prev_num = 0
for i in range(10):
    curr_num = i
    print(f"Current Number: {curr_num}")
    print(f"Previous Number: {prev_num}")
    print(f"Sum: {curr_num + prev_num}")
    prev_num = curr_num """

# Exercice 3

""" word = "pynative"
print(f"Original word is {word}")
even_words = word[0::2]

for char in even_words:
    print(char) """
    
# Exercise 4

""" def remove_chars(word, num):
    n = int(num)
    new_word = word[n:]
    print(new_word)
    
remove_chars("pynative", 4) """

# Exercise 5

""" a = 5
b = 10
print(f"Before Swap: a = {a}, b = {b}")
a , b = b , a
print(f"After Swap: a = {a}, b = {b}") """

# Exercise 6

""" number = 5
factorial = 1
for i in range(factorial, number+1):
    factorial = factorial * i
print(f"The factorial of 5 is {factorial}") """

# Exercise 7

""" fruits = ["apple", "banana", "cherry", "date", "elderberry"]
fruits.append("Kiwi")
fruits.pop(1)
print(fruits) """

# Exercise 8

""" text = "Python"
new_text = text[::-1]
print(f"Reversed: {new_text}") """

# Exercise 9

""" sentence = "Learning Python is fun!"
vowels = "aeiou"
count = 0

for char in sentence:
    if char in vowels:
        count += 1
print(f"Number of Vowels: {count}") """

# Exercise 10

""" nums = [45, 2, 89, 12, 7]
print(f"Maximum Number = {max(nums)}")
print(f"Minimum Number = {min(nums)}")
 """

# Exercise 11

""" data = [1, 2, 2, 3, 4, 4, 4, 5]
new_data = set(data)
data = list(new_data)
print("Unique List: ", data) """

# Exercise 12

""" def first_last(list1):
    print("Given list:", list1)
    first_num = list1[0]
    last_num = list1[-1]
    
    if first_num == last_num:
        return True
    else:
        return False
    
numbers_x = [10, 20, 30, 40, 10]
numbers_y = [75, 65, 35, 75, 30]
    
print("result is", first_last(numbers_x))
print("result is", first_last(numbers_y)) """

# Exercise 13

""" num_list = [10, 20, 33, 46, 55]
div_list = []

for num in num_list:
    if num % 5 == 0:
        div_list.append(num)
print("Divisible by 5: ", div_list) """

# Exercise 14

""" str_x = "Emma is good developer. Emma is a writer"
count = str_x.count("Emma")
print(f"Emma appeared {count} times") """

# Exercise 15
# Outer loop for rows
for num in range(1, 6):
    # Inner loop for repetition
    for i in range(num):
        print(num, end=" ") # end=" " keeps it on the same line
    # New line after each row
    print("\n")



