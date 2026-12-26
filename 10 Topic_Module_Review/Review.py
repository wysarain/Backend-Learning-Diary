# ==========================================
# STUDY GUIDE: CLASSES, METHODS & DOCSTRINGS
# ==========================================

# 1. Defining a basic class and method
class ClassName:
    def method_name(self, other_parameters):
        return other_parameters

obj = ClassName()
print("1. Basic Method Output:", obj.method_name("Hello OOP"))


# 2. Documenting classes, methods, and functions using docstrings
class DocumentedClass:
    """Documentation for the class."""
    def method_name(self, other_parameters):
        """Documentation for the method."""
        return other_parameters

def function_name(parameters):
    """Documentation for the function."""
    return parameters


# 3. Function with sample usage in docstring
def my_function(x):
    """
    Sample usage:
    >>> my_function("example input")
    "example output"
    """
    return x

print("\n2. Function Output:", my_function("example input"))


# 4. Retrieving and displaying docstrings (__doc__ and help)
print("\n3. Accessing __doc__:")
print(my_function.__doc__.strip())

function_explanation = function_name.__doc__
print("4. Stored Docstring:", function_explanation)

# Note: Interactive mode mein docstring dekhne ke liye help(my_function) use hota hai

