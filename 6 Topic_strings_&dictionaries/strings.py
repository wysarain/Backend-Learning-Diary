name = "Sasha"
color = 'Gold'
print("Name: " + name + ", Favorite color: " + color)


pet = "loooooooooooooooooooooooooooooooong cat"
len(pet)

pet = "loooooooooooooooooooooooooooooooong cat"
len(pet)

name = "Jaylen"
print(name[1])

name = "Jaylen"
print(name[5])
print(name[6])


text = "Random string with a lot of characters"
print(text[-1])
print(text[-2])

fruit = "Pineapple"
print(fruit[:4])
print(fruit[4:])


message = "A kong string with a silly typo"
message[2] = "l"
#This will throw an error

message = "A kong string with a silly typo"
new_message = message[0:2] + "l" + message[3:]
print(new_message)

pets="Cats & Dogs"
pets.index("&")
pets.index("C")
pets.index("Dog")
pets.index("s")

message = "This is a new message"
print(message)
message = "And another one"
print(message)

pets="Cats & Dogs"
"Dragons" in pets
"Cats" in pets


def replace_domain(email, old_domain, new_domain):
  if "@" + old_domain in email:
    index = email.index("@" + old_domain)
    new_email = email[:index] + "@" + new_domain
    return new_email
  return email

animals = "lions tigers and bears"
animals.index("g")

animals = "lions tigers and bears"
animals.index("bears")

animals = "lions tigers and bears"
"horses" in animals

"Mountains".upper()
"Mountains".lower()

answer = "YES"
if answer.lower() == "yes":
  print("User said yes")

" yes ".strip()

" yes ".strip()
" yes ".lstrip()
" yes ".rstrip()

"The number of times e occurs in this string is 4".count("e")

"Forest".endswith("rest")

"Forest".isnumeric()
"12345".isnumeric()

int("12345") + int("54321")

" ".join(["This", "is", "a", "phrase", "joined", "by", "spaces"])
"...".join(["This", "is", "a", "phrase", "joined", "by", "triple", "dots"])

"This is another example".split()

