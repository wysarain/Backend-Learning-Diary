# 1. Tuple define aur print karna
fullname = ('Grace', 'M', 'Hopper')
print("1. Fullname Tuple:", fullname)

# 2. Function jo multiple values ko tuple ke roop mein return karta hai
def convert_seconds(seconds):
    hours = seconds // 3600
    minutes = (seconds - hours * 3600) // 60
    remaining_seconds = seconds - hours * 3600 - minutes * 60
    return hours, minutes, remaining_seconds

# 3. Return type check karna
result = convert_seconds(5000)
print("2. Return Type:", type(result))

# 4. Pura tuple print karna
print("3. Result Tuple:", result)

# 5. Tuple ko alag-alag variables mein unpack karna
hours, minutes, seconds = result
print("4. Unpacked (5000s):", hours, minutes, seconds)

# 6. Function se direct variables mein unpack karna
hours, minutes, seconds = convert_seconds(1000)
print("5. Direct Unpack (1000s):", hours, minutes, seconds)
