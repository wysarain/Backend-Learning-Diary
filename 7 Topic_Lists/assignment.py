# ==========================================
# QUESTION 1: RENAME FILES USING FOR LOOP
# ==========================================
filenames = ["program.c", "stdio.hpp", "sample.hpp", "a.out", "math.hpp", "hpp.out"]

new_filenames = []
for filename in filenames:
    if filename.endswith("hpp"):
        new_filenames.append(filename.replace(".hpp", ".h"))
    else:
        new_filenames.append(filename)

print("Q1 Output:", new_filenames)
# Output: ['program.c', 'stdio.h', 'sample.h', 'a.out', 'math.h', 'hpp.out']


# ==========================================
# QUESTION 2: RENAME FILES USING LIST COMPREHENSION
# ==========================================
filenames = ["program.c", "stdio.hpp", "sample.hpp", "a.out", "math.hpp", "hpp.out"]

new_filenames = [filename.replace(".hpp", ".h") if filename.endswith("hpp") else filename for filename in filenames]

print("\nQ2 Output:", new_filenames)
# Output: ['program.c', 'stdio.h', 'sample.h', 'a.out', 'math.h', 'hpp.out']


# ==========================================
# QUESTION 3: PIG LATIN FUNCTION
# ==========================================
def pig_latin(text):
    say = ""
    # Separate the text into words
    words = text.split()
    for word in words:
        # Create the pig latin word and add it to the string
        say += word[1:] + word[0] + "ay "
    # Turn back into a phrase without trailing whitespace
    return say.strip()

print("\nQ3 Output 1:", pig_latin("hello how are you"))
print("Q3 Output 2:", pig_latin("programming in python is fun"))


# ==========================================
# QUESTION 4 & 5: MCQs ANSWERS
# ==========================================
# Q4: Which list method can be used to add a new element to a list at a specified index position?
# Answer: list.insert(index, x)

# Q5: What is the main thing that makes a tuple different from a list?
# Answer: A tuple is immutable


# ==========================================
# QUESTION 6: BIOGRAPHY LIST FUNCTION
# ==========================================
def biography_list(people):
    # Iterate over each "person" in the given "people" list of tuples.
    for person in people:
        # Separate the 3 items in each tuple into 3 variables
        name, age, profession = person
        # Format the required sentence
        print("{} is {} years old and works as {}.".format(name, age, profession))

print("\nQ6 Output:")
biography_list([("Ira", 30, "a Chef"), ("Raj", 35, "a Lawyer"), ("Maria", 25, "an Engineer")])


