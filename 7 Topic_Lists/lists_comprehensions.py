# 1. Normal for loop ke zariye 7 ke multiples ki list banana
multiples = []
for x in range(1, 11):
    multiples.append(x * 7)

print("1. Loop Multiples:", multiples)

# 2. List comprehension ke zariye 7 ke multiples ki list banana
multiples = [x * 7 for x in range(1, 11)]
print("2. Comprehension Multiples:", multiples)

# 3. Har string ki length nikalne ke liye list comprehension
languages = ["Python", "Perl", "Ruby", "Go", "Java", "C"]
lengths = [len(language) for language in languages]
print("3. Language Lengths:", lengths)

# 4. Condition (if) ke saath list comprehension (0 se 100 tak 3 par divide hone wale numbers)
z = [x for x in range(0, 101) if x % 3 == 0]
print("4. Multiples of 3:", z)

# ==========================================
# PART 1: STRINGS PRACTICE ASSIGNMENT
# ==========================================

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

print("Palindrome Test:", is_palindrome("Never Odd or Even"))

# 2. Convert Distance Function
def convert_distance(miles):
    km = miles * 1.6 
    result = "{} miles equals {:.1f} km".format(miles, km)
    return result

print("Distance Test:", convert_distance(12))

# 3. String Slicing
Weather = "Rainfall"
print("String Slicing:", Weather[:4])

# 4. Nametag Function
def nametag(first_name, last_name):
    return("{} {}.".format(first_name, last_name[0]))

print("Nametag Test:", nametag("Jane", "Smith"))

# 5. Replace Ending Function
def replace_ending(sentence, old, new):
    if sentence.endswith(old):
        i = len(sentence) - len(old)
        new_sentence = sentence[:i] + new
        return new_sentence
    return sentence

print("Replace Ending:", replace_ending("It's raining cats and cats", "cats", "dogs"))


# ==========================================
# PART 2: MODIFYING LISTS
# ==========================================

# 1. Append
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.append("Kiwi")
print("\n1. Append:", fruits)

# 2. Insert at index 0
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
print("2. Insert at 0:", fruits)

# 3. Insert at index 25
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
fruits.insert(25, "Peach")
print("3. Insert at 25:", fruits)

# 4. Remove by value
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
fruits.insert(25, "Peach")
fruits.remove("Melon")
print("4. Remove 'Melon':", fruits)

# 5. Safe check before removing
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
if "Pear" in fruits:
    fruits.remove("Pear")
else:
    print("5. Safe Check: 'Pear' list mein mojood nahi hai.")

# 6. Pop by index
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
fruits.insert(25, "Peach")
fruits.remove("Melon")
fruits.pop(3)
print("6. Pop index 3:", fruits)

# 7. Replace by index
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
fruits.insert(25, "Peach")
fruits.remove("Melon")
fruits.pop(3)
fruits[2] = "Strawberry"
print("7. Replace index 2:", fruits)


# ==========================================
# PART 3: LISTS AND TUPLES
# ==========================================

fullname = ('Grace', 'M', 'Hopper')
print("\nFullname Tuple:", fullname)

def convert_seconds(seconds):
    hours = seconds // 3600
    minutes = (seconds - hours * 3600) // 60
    remaining_seconds = seconds - hours * 3600 - minutes * 60
    return hours, minutes, remaining_seconds

result = convert_seconds(5000)
print("Return Type:", type(result))
print("Result Tuple:", result)

hours, minutes, seconds = result
print("Unpacked (5000s):", hours, minutes, seconds)

hours, minutes, seconds = convert_seconds(1000)
print("Direct Unpack (1000s):", hours, minutes, seconds)


# ==========================================
# PART 4: ITERATING OVER LISTS AND TUPLES
# ==========================================

animals = ["Lion", "Zebra", "Dolphin", "Monkey"]
chars = 0
for animal in animals:
    chars += len(animal)

print("\nTotal characters: {}, Average length: {}".format(chars, chars/len(animals)))

winners = ["Ashley", "Dylan", "Reese"]
print("Winners List:")
for index, person in enumerate(winners):
    print("{} - {}".format(index + 1, person))

def full_emails(people):
    result = []
    for email, name in people:
        result.append("{} <{}>".format(name, email))
    return result

print("Full Emails:", full_emails([("alex@example.com", "Alex Diego"), ("shay@example.com", "Shay Brandt")]))


# ==========================================
# PART 5: LIST COMPREHENSIONS
# ==========================================

multiples = []
for x in range(1, 11):
    multiples.append(x * 7)
print("\nLoop Multiples:", multiples)

multiples = [x * 7 for x in range(1, 11)]
print("Comprehension Multiples:", multiples)

languages = ["Python", "Perl", "Ruby", "Go", "Java", "C"]
lengths = [len(language) for language in languages]
print("Language Lengths:", lengths)

z = [x for x in range(0, 101) if x % 3 == 0]
print("Multiples of 3:", z)

