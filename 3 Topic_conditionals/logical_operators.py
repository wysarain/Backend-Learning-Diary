# Logical operators are used to construct more complex expressions. You can make complex comparisons by joining comparison statements together using the logical operators: and, or, not. Complex comparisons return a Boolean (True or False) result. 

# and 

# Both sides of the statement being evaluated must be True for the whole statement to be True. 

# Example: (5 > 1 and 5 < 10) = True

# or 

# If either side of the comparison is True, then the whole statement is True. 

# Example: (color = "blue" or color = "green") = True

# not 

# Inverts the Boolean result of the statement immediately following it. So, if a statement evaluates to True, and we put the not operator in front of it, it would become False. 

# Example: (not "A" == "A") = False
# print((6*3 >= 18) and (9+9 <= 36/2))
print((6*3 >= 18) and (9+9 <= 36/2))
a = 20 
if (a > 21 ):
      print("false")


new1 = "awais"
new2= "awais"
if new1 == new2  :
    print("Name match")

print(10>1)
#True
print("cat" == "dog")
#False
print (1 != 2)
#True

print("Yellow" > "Cyan" and "Brown" > "Magenta")
#False

print(not 42 == "Answer")
#True

print(25 > 50 or 1 != 2)
#True

def strings2(name , name2):
       if (name == name2): 
           return "matched"
       

name = "new"
name2 = "new2"
print("is the name and name2 are same : " , strings2(name,name2))