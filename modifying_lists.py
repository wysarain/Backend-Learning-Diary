# 1. List ke end mein item add karna (.append)
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.append("Kiwi")
print("1. Append:", fruits)

# 2. Specific index par item add karna (.insert)
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
print("2. Insert at index 0:", fruits)

# 3. List ki length se zyada index par item add karna (.insert)
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
fruits.insert(25, "Peach")
print("3. Insert at index 25:", fruits)

# 4. Item ko naam se remove karna (.remove)
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
fruits.insert(25, "Peach")
fruits.remove("Melon")
print("4. Remove 'Melon':", fruits)

# 5. Error-free check (agar item list mein na ho)
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
if "Pear" in fruits:
    fruits.remove("Pear")
else:
    print("5. Safe Check: 'Pear' list mein mojood nahi hai.")

# 6. Index ke zariye item remove karna (.pop)
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
fruits.insert(25, "Peach")
fruits.remove("Melon")
fruits.pop(3)
print("6. Pop index 3:", fruits)

# 7. Existing item ko replace karna (Indexing)
fruits = ["Pineapple", "Banana", "Apple", "Melon"]
fruits.insert(0, "Orange")
fruits.insert(25, "Peach")
fruits.remove("Melon")
fruits.pop(3)
fruits[2] = "Strawberry"
print("7. Replace index 2:", fruits)


