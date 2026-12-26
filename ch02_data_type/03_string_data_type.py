# ========================================
# Python String Data Type
# ========================================

# ========================================
# 1. String
# ========================================
# Unicode Point and Immutable

# String Literal
# "Single Line String"
# 'Single Line String'
# """Multiple Line String"""
# '''Multiple Line String'''
# str(Iterable)

string1 = 'Hello!'
string2 = "Python"
string3 = """Hello!
Python"""
string4 = '''Hello!
Python'''

print(string1)
print(string2)
print(string3)
print(string4)

# str Class and Object & Instance
print(type(string1))
print(type(string2))
print(type(string3))
print(type(string4))

# Escape Sequences
print("Hello!\nPython")  # Newline
print("Hello\tPython")  # Tab
print("Hello\\Python")  # Backslash
print("Python\rHello! Python")  # Carriage return
print("Hello!  \bPython")  # Backspace
print("Hello! Python\0")  # Null character
print("It's \"Python\"")  # Single quote & Double quote

# Raw String
string = r"Hello!\Python"

print(string)
print(type(string))

# ========================================
# 2. String Indexing
# ========================================

string = "Python"

# Positive Indexing
print(string[0])
print(string[1])
print(string[2])
print(string[3])
print(string[4])
print(string[5])

print(type(string[0]))
print(type(string[1]))
print(type(string[2]))
print(type(string[3]))
print(type(string[4]))
print(type(string[5]))

# Negative Indexing
print(string[-1])
print(string[-2])
print(string[-3])
print(string[-4])
print(string[-5])
print(string[-6])

print(type(string[-1]))
print(type(string[-2]))
print(type(string[-3]))
print(type(string[-4]))
print(type(string[-5]))
print(type(string[-6]))

# ========================================
# 3. String Slicing
# ========================================
# string[start:end:step]
# end is not contained
# start and end can be either Positive Index or Negative Index

string = "Hello! Python"

# Forward without step
print(string[0:13])
print(string[0:6])
print(string[:6])
print(string[7:13])
print(string[7:])

print(type(string[0:13]))
print(type(string[0:6]))
print(type(string[:6]))
print(type(string[7:13]))
print(type(string[7:]))

# Forward with step
print(string[::1])
print(string[0:6:1])
print(string[0:-7:1])
print(string[-13:6:1])
print(string[-13:-7:1])

print(type(string[::1]))
print(type(string[0:6:1]))
print(type(string[0:-7:1]))
print(type(string[-13:6:1]))
print(type(string[-13:-7:1]))

# Backward with step
print(string[::-1])
print(string[13:6:-1])
print(string[13:-7:-1])
print(string[-1:6:-1])
print(string[-1:-7:-1])

print(type(string[::-1]))
print(type(string[13:6:-1]))
print(type(string[13:-7:-1]))
print(type(string[-1:6:-1]))
print(type(string[-1:-7:-1]))

# ========================================
# 4. String Concatenation & Repetition
# ========================================
# String Concatenation

string1 = "Hello!"
string2 = "Python"

string = string1 + " " + string2

print(string)
print(type(string))

# String Repetition

string = "Python"

string = string * 3

print(string)
print(type(string))

# ========================================
# 5. String Built-in Functions
# ========================================
# Unicode Conversion

print(ord("A"))
print(chr(65))

# ========================================
# 6. String Methods
# ========================================
# Case Conversion

String = "hello! python"

String1 = string.upper()
String2 = string.lower()
String3 = string.title()
String4 = string.capitalize()

print(String1)
print(String2)
print(String3)
print(String4)

print(type(String1))
print(type(String2))
print(type(String3))
print(type(String4))

# Whitespace Removal

string = "  Hello! Python  "

string1 = string.strip()
string2 = string.lstrip()
string3 = string.rstrip()

print(string1)
print(string2)
print(string3)

print(type(string1))
print(type(string2))
print(type(string3))

# String Replacement

string = "Hello! World"
string = string.replace("World", "Python")

print(string)
print(type(string))

# String Splitting

string = "Hello! Python"

list = string.split(" ")

print(list)
print(type(list))

# String Joining

list = ["Hello!", "Python"]

string = " ".join(list)

print(string)
print(type(string))

# Searching

string = "Hello! Python"

find = string.find("Python")
index = string.index("P")
count = string.count("o")

print(find)
print(type(find))

print(index)
print(type(index))

print(count)
print(type(count))

# Prefix and Suffix

string = "Hello! Python"

start = string.startswith("Hello!")
end = string.endswith("Python")

print(start)
print(type(start))

print(end)
print(type(end))

# ========================================
# 7. String Formatting
# ========================================
# f-string

python = "Python"

string = f"Hello! {python}"

print(string)
print(type(string))

# format()

string = "Hello! {0}{version}".format("Python", version=3)

print(string)
print(type(string))

# % Format Code

string = "Hello! %s%d, %f%%" % ("Python", 3, 100)

print(string)
print(type(string))
