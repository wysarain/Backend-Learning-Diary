# =====================================================================
# SECTION 1: REVIEW - ITERATING OVER THE CONTENTS OF A DICTIONARY
# =====================================================================

# 1. Dictionary ki keys par loop chalana
file_counts = {"jpg": 10, "txt": 14, "csv": 2, "py": 23}
print("1.1 Dictionary Keys:")
for extension in file_counts:
    print(extension)

# 2. .items() ke zariye keys aur values dono ek saath nikalna
print("\n1.2 Keys and Values (.items):")
for ext, amount in file_counts.items():
    print("There are {} files with the .{} extension".format(amount, ext))

# 3. .keys() aur .values() ko print karna
print("\n1.3 All Keys:", file_counts.keys())
print("1.4 All Values:", file_counts.values())

# 4. Sirf values par loop chalana (.values)
print("\n1.5 Loop over Values:")
for value in file_counts.values():
    print(value)

# 5. String mein har letter ki frequency nikalne ka function
def count_letters(text):
    result = {}
    for letter in text:
        if letter not in result:
            result[letter] = 0
        result[letter] += 1
    return result

print("\n1.6 Letter Counts:")
print("aaaaa ->", count_letters("aaaaa"))
print("tenant ->", count_letters("tenant"))
print("long string ->", count_letters("a long string with a lot of letters"))


# =====================================================================
# SECTION 2: STUDY GUIDE - DICTIONARY METHODS
# =====================================================================

# 1. Basic Dictionary & .get() Method
my_dictionary = {"keyA": ["value1", "value2"], "keyB": ["value3", "value4"]}
print("\n2.1 Basic Dict:", my_dictionary)

pet_dictionary = {
    "dogs": ["Yorkie", "Collie", "Bulldog"], 
    "cats": ["Persian", "Scottish Fold", "Siberian"], 
    "rabbits": ["Angora", "Holland Lop", "Harlequin"]
}
print("2.2 Get Dogs:", pet_dictionary.get("dogs", 0))

pet_list = ["Yorkie", "Collie", "Bulldog", "Persian", "Scottish Fold", "Siberian", "Angora", "Holland Lop", "Harlequin"]
print("2.3 Slice List:", pet_list[0:3])

# 2. Skill Group 1: Sum Dictionary Values
def sum_server_use_time(Server):
    total_use_time = 0.0
    for key, value in Server.items():
        total_use_time += value
    return round(total_use_time, 2)

FileServer = {"EndUser1": 2.25, "EndUser2": 4.5, "EndUser3": 1, "EndUser4": 3.75, "EndUser5": 0.6, "EndUser6": 8}
print("\n2.4 Total Server Use Time:", sum_server_use_time(FileServer))

# 3. Skill Group 2: Nested Loops (Full Names)
def list_full_names(employee_dictionary):
    full_names = []
    for last_name, first_names in employee_dictionary.items():
        for first_name in first_names:
            full_names.append(first_name + " " + last_name)
    return full_names

print("\n2.5 Full Names:", list_full_names({"Ali": ["Muhammad", "Amir", "Malik"], "Devi": ["Ram", "Amaira"], "Chen": ["Feng", "Li"]}))

# 4. Skill Group 3: Inverting a Dictionary
def invert_resource_dict(resource_dictionary):
    new_dictionary = {}
    for resource_group, resources in resource_dictionary.items():
        for resource in resources:
            if resource in new_dictionary:
                new_dictionary[resource].append(resource_group)
            else:
                new_dictionary[resource] = [resource_group]
    return new_dictionary

print("\n2.6 Inverted Dict:", invert_resource_dict({
    "Hard Drives": ["IDE HDDs", "SCSI HDDs"],
    "PC Parts": ["IDE HDDs", "SCSI HDDs", "High-end video cards", "Basic video cards"], 
    "Video Cards": ["High-end video cards", "Basic video cards"]
}))


# =====================================================================
# SECTION 3: DICTIONARIES PRACTICE ASSIGNMENT
# =====================================================================

# Question 1: email_list function
def email_list(domains):
    emails = []
    for domain, users in domains.items():
        for user in users:
            emails.append("{}@{}".format(user, domain))
    return emails

print("\n3.1 Email List:", email_list({
    "gmail.com": ["clark.kent", "diana.prince", "peter.parker"], 
    "yahoo.com": ["barbara.gordon", "jean.grey"], 
    "hotmail.com": ["bruce.wayne"]
}))

# Question 2: groups_per_user function
def groups_per_user(group_dictionary):
    user_groups = {}
    for group, users in group_dictionary.items():
        for user in users:
            if user not in user_groups:
                user_groups[user] = []
            user_groups[user].append(group)
    return user_groups

print("\n3.2 Groups Per User:", groups_per_user({
    "local": ["admin", "userA"],
    "public": ["admin", "userB"],
    "administrator": ["admin"]
}))

# Question 3 & 4: MCQs
# Q3 Answer (wardrobe.update): {'shirt': ['red', 'blue', 'white'], 'jeans': ['white'], 'scarf': ['yellow'], 'socks': ['black', 'brown']}
# Q4 Answer (Advantage): It’s quicker and easier to find a specific element in a dictionary

# Question 5: add_prices function
def add_prices(basket):
    total = 0
    for item, price in basket.items():
        total += price
    return round(total, 2)  

groceries = {
    "bananas": 1.56, "apples": 2.50, "oranges": 0.99, "bread": 4.59, 
    "coffee": 6.99, "milk": 3.39, "eggs": 2.98, "cheese": 5.44
}
print("\n3.5 Total Groceries Price:", add_prices(groceries))
