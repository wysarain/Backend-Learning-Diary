# ==========================================
# 1. RANGE & LEN() WITH LOOPS
# ==========================================
some_list = ["a", "b", "c"]
for x in range(len(some_list)):
    print("Index:", x)


# ==========================================
# 2. TUPLE() OPERATOR & SYNTAX
# ==========================================
my_list = [1, 2, 3, 4]
my_tuple = tuple(my_list)
print("\nTuple from list:", my_tuple)

my_tuple_no_parens = 1, 2, 3, 4
print("Tuple without parens:", my_tuple_no_parens)


# ==========================================
# 3. TUPLES WITH MUTABLE OBJECTS
# ==========================================
mutable_tuple = (1, 2, ['a', 'b', 'c'])
mutable_tuple[2][0] = 'x'
print("\nModified list inside tuple:", mutable_tuple)


# ==========================================
# 4. RETURNING MULTIPLE VALUES (UNPACKING)
# ==========================================
def calculate_numbers(a, b):
    return a + b, a - b, a * b, a / b

result = calculate_numbers(10, 2)
print("\nReturned Tuple:", result)

add_result, sub_result, mul_result, div_result = calculate_numbers(10, 2)
print("Unpacked Add & Sub:", add_result, sub_result)


# ==========================================
# 5. LIST COMPREHENSIONS & GENERATOR TUPLE
# ==========================================
doubled_list = [x * 2 for x in range(1, 11)]
print("\nDoubled List:", doubled_list)

tens_list = [x for x in range(1, 101) if x % 10 == 0]
print("Tens List:", tens_list)

gen_tuple = tuple(i for i in (1, 2, 3))
print("Tuple from generator:", gen_tuple)


# ==========================================
# 6. SKILL GROUP 1: MODIFYING LIST WITH FOR LOOP
# ==========================================
years = ["January 2023", "May 2025", "April 2023", "August 2024", "September 2025", "December 2023"]
updated_years = []

for year in years:
    if year.endswith("2023"):
        new = year.replace("2023", "2024")
        updated_years.append(new)
    else:
        updated_years.append(year)

print("\nSkill Group 1 (Loop):", updated_years)


# ==========================================
# 7. SKILL GROUP 2: SQUARES LIST COMPREHENSION
# ==========================================
def squares(start, end):
    return [n * n for n in range(start, end + 1)]

print("\nSkill Group 2 (Squares):")
print(squares(2, 3))
print(squares(1, 5))
print(squares(0, 10))


# ==========================================
# 8. SKILL GROUP 3: MODIFYING LIST WITH COMPREHENSION
# ==========================================
years = ["January 2023", "May 2025", "April 2023", "August 2024", "September 2025", "December 2023"]
updated_years_comp = [year.replace("2023", "2024") if year[-4:] == "2023" else year for year in years]
print("\nSkill Group 3 (Comprehension):", updated_years_comp)


# ==========================================
# 9. SKILL GROUP 4: SPLIT, SLICE & CONCATENATE
# ==========================================
def change_string(given_string):
    new_string = ""
    new_list = given_string.split()
    for element in new_list:
        new_string += element[1:] + "-" + element[0] + " "
    return new_string.strip()

print("\nSkill Group 4 (Change String):", change_string("1one 2two 3three 4four 5five"))


# ==========================================
# 10. SKILL GROUP 5: JOINING LIST ELEMENTS
# ==========================================
def list_elements(list_name, elements):
    return "The " + list_name + " list includes: " + ", ".join(elements)

print("\nSkill Group 5 (Join):", list_elements("Printers", ["Color Printer", "Black and White Printer", "3-D Printer"]))


# ==========================================
# 11. SKILL GROUP 6: MAP() FUNCTION
# ==========================================
def add_one(number):
    return number + 1

numbers = [1, 2, 3, 4, 5]
result_map = map(add_one, numbers)
print("\nSkill Group 6 (Map):", list(result_map))


# ==========================================
# 12. SKILL GROUP 7: ZIP() FUNCTION
# ==========================================
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
combined = zip(names, ages)
print("\nSkill Group 7 (Zip):", list(combined))

