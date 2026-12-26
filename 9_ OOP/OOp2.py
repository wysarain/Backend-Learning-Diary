# ==========================================
# SPECIAL METHODS: __init__ AND __str__
# ==========================================

# 1. Class with only __init__ constructor
class AppleInitOnly:
    def __init__(self, color, flavor):
        self.color = color
        self.flavor = flavor

jonagold_basic = AppleInitOnly("red", "sweet")
print("1. Color attribute:", jonagold_basic.color)


# 2. Class with both __init__ and __str__ special methods
class Apple:
    def __init__(self, color, flavor):
        self.color = color
        self.flavor = flavor
        
    def __str__(self):
        return "This apple is {} and its flavor is {}".format(self.color, self.flavor)

jonagold = Apple("red", "sweet")
print("2. Formatted object:", jonagold)

