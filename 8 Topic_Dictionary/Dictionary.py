# =====================================================================
# SECTION 1: STRINGS PRACTICE ASSIGNMENT
# =====================================================================

# 1. Palindrome Check Function
def is_palindrome(input_string):
    new_string = ""
    reverse_string = ""
    for letter in input_string:
        if letter != " ":
            new_string = new_string + letter
            reverse_string = letter + reverse_string
    if new_string.lower() == reverse_string.lower():
        return True
    return False

print("1.1 Palindrome:", is_palindrome("Never Odd or Even"))

# 2. Convert Distance Function
def convert_distance(miles):
    km = miles * 1.6 
    result = "{} miles equals {:.1f} km".format(miles, km)
    return result

print("1.2 Distance:", convert_distance(12))

# 3. String Slicing
Weather = "Rainfall"
print("1.3 Slicing:", Weather[:4])

# 4. Nametag Function
def nametag(first_name, last_name):
    return("{} {}.".format(first_name, last_name[0]))

print("1.4 Nametag:", nametag("Jane", "Smith"))

# 5. Replace Ending Function
def replace_ending(sentence, old, new):
    if sentence.endswith(old):
        i = len(sentence) - len(old)
        new_sentence = sentence[:i] + new
        return new_sentence
    return sentence

print("1.5 Replace Ending:", replace_ending("It's raining cats and cats", "cats", "dogs"))


# =====================================================================
# SECTION 2: MODIFYING LISTS
# =====================================================================

# 1. Append
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.append("Kiwi")
print("\n2.1 Append:", fruits)

# 2. Insert at index 0
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
print("2.2 Insert at 0:", fruits)

# 3. Insert at index 25
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
fruits.insert(25, "Peach")
print("2.3 Insert at 25:", fruits)

# 4. Remove by value
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
fruits.insert(25, "Peach")
fruits.remove("Melon")
print("2.4 Remove 'Melon':", fruits)

# 5. Safe check before removing
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
if "Pear" in fruits:
    fruits.remove("Pear")
else:
    print("2.5 Safe Check: 'Pear' list mein mojood nahi hai.")

# 6. Pop by index
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
fruits.insert(25, "Peach")
fruits.remove("Melon")
fruits.pop(3)
print("2.6 Pop index 3:", fruits)

# 7. Replace by index
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
fruits.insert(25, "Peach")
fruits.remove("Melon")
fruits.pop(3)
fruits[2] = "Strawberry"
print("2.7 Replace index 2:", fruits)


# =====================================================================
# SECTION 3: LISTS AND TUPLES
# =====================================================================

fullname = ('Grace', 'M', 'Hopper')
print("\n3.1 Fullname Tuple:", fullname)

def convert_seconds(seconds):
    hours = seconds // 3600
    minutes = (seconds - hours * 3600) // 60
    remaining_seconds = seconds - hours * 3600 - minutes * 60
    return hours, minutes, remaining_seconds

result = convert_seconds(5000)
print("3.2 Return Type:", type(result))
print("3.3 Result Tuple:", result)

hours, minutes, seconds = result
print("3.4 Unpacked (5000s):", hours, minutes, seconds)

hours, minutes, seconds = convert_seconds(1000)
print("3.5 Direct Unpack (1000s):", hours, minutes, seconds)


# =====================================================================
# SECTION 4: ITERATING OVER LISTS AND TUPLES
# =====================================================================

animals = ["Lion", "Zebra", "Dolphin", "Monkey"]
chars = 0
for animal in animals:
    chars += len(animal)

print("\n4.1 Total characters: {}, Average length: {}".format(chars, chars/len(animals)))

winners = ["Ashley", "Dylan", "Reese"]
print("4.2 Winners List:")
for index, person in enumerate(winners):
    print("{} - {}".format(index + 1, person))

def full_emails(people):
    result = []
    for email, name in people:
        result.append("{} <{}>".format(name, email))
    return result

print("4.3 Full Emails:", full_emails([("alex@example.com", "Alex Diego"), ("shay@example.com", "Shay Brandt")]))


# =====================================================================
# SECTION 5: LIST COMPREHENSIONS
# =====================================================================

multiples = []
for x in range(1, 11):
    multiples.append(x * 7)
print("\n5.1 Loop Multiples:", multiples)

multiples = [x * 7 for x in range(1, 11)]
print("5.2 Comprehension Multiples:", multiples)

languages = ["Python", "Perl", "Ruby", "Go", "Java", "C"]
lengths = [len(language) for language in languages]
print("5.3 Language Lengths:", lengths)

z = [x for x in range(0, 101) if x % 3 == 0]
print("5.4 Multiples of 3:", z)


# =====================================================================
# SECTION 6: STUDY GUIDE - LIST OPERATIONS & METHODS
# =====================================================================

# 1. Range & Len
some_list = ["a", "b", "c"]
for x in range(len(some_list)):
    print("\n6.1 Index:", x)

# 2. Tuple Operator & Syntax
my_list = [1, 2, 3, 4]
my_tuple = tuple(my_list)
my_tuple_no_parens = 1, 2, 3, 4
print("6.2 Tuples:", my_tuple, my_tuple_no_parens)

# 3. Tuples with Mutable Objects
mutable_tuple = (1, 2, ['a', 'b', 'c'])
mutable_tuple[2][0] = 'x'
print("6.3 Modified Tuple:", mutable_tuple)

# 4. Returning Multiple Values
def calculate_numbers(a, b):
    return a + b, a - b, a * b, a / b

add_result, sub_result, mul_result, div_result = calculate_numbers(10, 2)
print("6.4 Unpacked Math:", add_result, sub_result, mul_result, div_result)

# 5. Generator Tuple
gen_tuple = tuple(i for i in (1, 2, 3))
print("6.5 Generator Tuple:", gen_tuple)

# 6. Skill Group 1: Modify List with Loop
years = ["January 2023", "May 2025", "April 2023", "August 2024", "September 2025", "December 2023"]
updated_years = []
for year in years:
    if year.endswith("2023"):
        updated_years.append(year.replace("2023", "2024"))
    else:
        updated_years.append(year)
print("6.6 Updated Years (Loop):", updated_years)

# 7. Skill Group 2: Squares List Comprehension
def squares(start, end):
    return [n * n for n in range(start, end + 1)]
print("6.7 Squares:", squares(2, 3), squares(1, 5))

# 8. Skill Group 3: Modify List with Comprehension
updated_years_comp = [year.replace("2023", "2024") if year[-4:] == "2023" else year for year in years]
print("6.8 Updated Years (Comp):", updated_years_comp)

# 9. Skill Group 4: Split, Slice & Concatenate
def change_string(given_string):
    new_string = ""
    new_list = given_string.split()
    for element in new_list:
        new_string += element[1:] + "-" + element[0] + " "
    return new_string.strip()
print("6.9 Change String:", change_string("1one 2two 3three 4four 5five"))

# 10. Skill Group 5: Joining List Elements
def list_elements(list_name, elements):
    return "The " + list_name + " list includes: " + ", ".join(elements)
print("6.10 Join:", list_elements("Printers", ["Color Printer", "Black and White Printer", "3-D Printer"]))

# 11. Skill Group 6: Map Function
def add_one(number):
    return number + 1
numbers = [1, 2, 3, 4, 5]
print("6.11 Map:", list(map(add_one, numbers)))

# 12. Skill Group 7: Zip Function
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
print("6.12 Zip:", list(zip(names, ages)))


# =====================================================================
# SECTION 7: LISTS PRACTICE ASSIGNMENT
# =====================================================================

# Question 1: Rename files using for loop
filenames = ["program.c", "stdio.hpp", "sample.hpp", "a.out", "math.hpp", "hpp.out"]
new_filenames_loop = []
for filename in filenames:
    if filename.endswith("hpp"):
        new_filenames_loop.append(filename.replace(".hpp", ".h"))
    else:
        new_filenames_loop.append(filename)
print("\n7.1 Rename Loop:", new_filenames_loop)

# Question 2: Rename files using list comprehension
new_filenames_comp = [filename.replace(".hpp", ".h") if filename.endswith("hpp") else filename for filename in filenames]
print("7.2 Rename Comp:", new_filenames_comp)

# Question 3: Pig Latin function
def pig_latin(text):
    say = ""
    words = text.split()
    for word in words:
        say += word[1:] + word[0] + "ay "
    return say.strip()
print("7.3 Pig Latin:", pig_latin("hello how are you"))

# Question 4 & 5: MCQs
# Q4 Answer: list.insert(index, x)
# Q5 Answer: A tuple is immutable

# Question 6: Biography list function
def biography_list(people):
    for person in people:
        name, age, profession = person
        print("{} is {} years old and works as {}.".format(name, age, profession))

print("7.6 Biography List:")
biography_list([("Ira", 30, "a Chef"), ("Raj", 35, "a Lawyer"), ("Maria", 25, "an Engineer")])

