# ==========================================
# 1. DICTIONARY & LIST EXAMPLES
# ==========================================
my_dictionary = {"keyA": ["value1", "value2"], "keyB": ["value3", "value4"]}
print("1. Basic Dict:", my_dictionary)

pet_dictionary = {
    "dogs": ["Yorkie", "Collie", "Bulldog"], 
    "cats": ["Persian", "Scottish Fold", "Siberian"], 
    "rabbits": ["Angora", "Holland Lop", "Harlequin"]
}
print("2. Get Dogs:", pet_dictionary.get("dogs", 0))

pet_list = ["Yorkie", "Collie", "Bulldog", "Persian", "Scottish Fold", "Siberian", "Angora", "Holland Lop", "Harlequin"]
print("3. Slice List:", pet_list[0:3])


# ==========================================
# 2. SKILL GROUP 1: SUM DICTIONARY VALUES
# ==========================================
def sum_server_use_time(Server):
    total_use_time = 0.0
    for key, value in Server.items():
        total_use_time += value
    return round(total_use_time, 2)

FileServer = {"EndUser1": 2.25, "EndUser2": 4.5, "EndUser3": 1, "EndUser4": 3.75, "EndUser5": 0.6, "EndUser6": 8}
print("\n4. Total Server Use Time:", sum_server_use_time(FileServer))


# ==========================================
# 3. SKILL GROUP 2: NESTED LOOPS (FULL NAMES)
# ==========================================
def list_full_names(employee_dictionary):
    full_names = []
    for last_name, first_names in employee_dictionary.items():
        for first_name in first_names:
            full_names.append(first_name + " " + last_name)
    return full_names

print("\n5. Full Names:", list_full_names({"Ali": ["Muhammad", "Amir", "Malik"], "Devi": ["Ram", "Amaira"], "Chen": ["Feng", "Li"]}))


# ==========================================
# 4. SKILL GROUP 3: INVERTING A DICTIONARY
# ==========================================
def invert_resource_dict(resource_dictionary):
    new_dictionary = {}
    for resource_group, resources in resource_dictionary.items():
        for resource in resources:
            if resource in new_dictionary:
                new_dictionary[resource].append(resource_group)
            else:
                new_dictionary[resource] = [resource_group]
    return new_dictionary

print("\n6. Inverted Dict:", invert_resource_dict({
    "Hard Drives": ["IDE HDDs", "SCSI HDDs"],
    "PC Parts": ["IDE HDDs", "SCSI HDDs", "High-end video cards", "Basic video cards"], 
    "Video Cards": ["High-end video cards", "Basic video cards"]
}))
