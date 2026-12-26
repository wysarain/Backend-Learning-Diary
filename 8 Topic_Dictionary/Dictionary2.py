# ==========================================
# ITERATING OVER DICTIONARIES
# ==========================================

# 1. Dictionary ki keys par loop chalana
file_counts = {"jpg": 10, "txt": 14, "csv": 2, "py": 23}
print("1. Keys:")
for extension in file_counts:
    print(extension)

# 2. .items() ke zariye keys aur values dono ek saath nikalna
print("\n2. Keys and Values (.items):")
for ext, amount in file_counts.items():
    print("There are {} files with the .{} extension".format(amount, ext))

# 3. .keys() aur .values() ko print karna
print("\n3. All Keys:", file_counts.keys())
print("4. All Values:", file_counts.values())

# 4. Sirf values par loop chalana (.values)
print("\n5. Loop over Values:")
for value in file_counts.values():
    print(value)

# 5. String mein har letter ki ginti (frequency) nikalne ka function
def count_letters(text):
    result = {}
    for letter in text:
        if letter not in result:
            result[letter] = 0
        result[letter] += 1
    return result

print("\n6. Letter Counts:")
print("aaaaa ->", count_letters("aaaaa"))
print("tenant ->", count_letters("tenant"))
print("long string ->", count_letters("a long string with a lot of letters"))

