# 1. List par loop chala kar total characters aur average length nikalna
animals = ["Lion", "Zebra", "Dolphin", "Monkey"]
chars = 0
for animal in animals:
    chars += len(animal)

print("1. Total characters: {}, Average length: {}".format(chars, chars/len(animals)))

# 2. enumerate() ka istemal kar ke index aur value ek saath nikalna
winners = ["Ashley", "Dylan", "Reese"]
print("\n2. Winners List:")
for index, person in enumerate(winners):
    print("{} - {}".format(index + 1, person))

# 3. Tuples ki list ko unpack kar ke formatted email list banana
def full_emails(people):
    result = []
    for email, name in people:
        result.append("{} <{}>".format(name, email))
    return result

print("\n3. Full Emails:", full_emails([("alex@example.com", "Alex Diego"), ("shay@example.com", "Shay Brandt")]))

