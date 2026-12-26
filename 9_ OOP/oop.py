# ==========================================
# CONSTRUCTORS & SPECIAL METHODS (OOP)
# ==========================================

# 1. Basic Constructor (__init__) with default values
class AppleBasic:
    def __init__(self):
        self.color = "red"
        self.flavor = "sweet"

honeycrisp_basic = AppleBasic()
print("1. Basic Constructor:", honeycrisp_basic.color)


# 2. Constructor with custom arguments
class AppleCustom:
    def __init__(self, color, flavor):
        self.color = color
        self.flavor = flavor

honeycrisp = AppleCustom("red", "sweet")
fuji = AppleCustom("red", "tart")
print("\n2. Custom Arguments:")
print("Honeycrisp flavor:", honeycrisp.flavor)
print("Fuji flavor:", fuji.flavor)


# 3. Overriding __str__ special (dunder) method
class Apple:
    def __init__(self, color, flavor):
        self.color = color
        self.flavor = flavor

    def __str__(self):
        return "an apple which is {} and {}".format(self.color, self.flavor)

honeycrisp_str = Apple("red", "sweet")
print("\n3. Custom __str__ Output:", honeycrisp_str)


