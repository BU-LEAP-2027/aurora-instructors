print(type(5))                  # int: your usual 'whole' numbers
print(type(5.5))                # float: numbers with a decimal point
print(type("I am a string"))    # str: any sort of text
print(type(True))               # bool: True or False
print(type(None))               # when something does not exist
print(type([1, 2, 3]))          # list: collection of 'stuff' of any type

### You can also convert between different types of data:
print(f"   {int("5")} is of type {type(int("5"))}")
print(f"   {str(5.42)} is of type {type(str(5.42))}")
print(f"   {float(5)} is of type {type(float(5))}")
print(f"   {bool(5.42)} is of type {type(bool(5.42))}")

# Sometimes it will not work
print(f"   {int("abcdef")} is of type {type(int("abcdef"))}")