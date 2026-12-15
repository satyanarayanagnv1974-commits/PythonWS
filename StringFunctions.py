input_string = "This is a sample string"
my_list = input_string.strip().split(" ")

def input_selection():
    
    menu = """
    String Methods:::::
    1. strip()
    2. capitalize()
    3. title()
    4. lower()
    5. upper()
    6. lstrip()
    7. rstrip()
    8. removeprefix()
    9. removesuffix()
   10. find()
   11. replace()
   12. count()
   13. join()
   14. isalpha()
   15. isalnum()
   16. isdigit()
   17. startswith()
   18. endswith()
"""

    print(menu)

    choice = int(input("\nEnter a selection value: "))

    match choice:
        case 1:
            string_strip()
        case 2:
            string_capitalize()
        case 3:
            string_title()
        case 4:
            string_lowercase()
        case 5:
            string_uppercase()
        case 6:
            string_lstrip()
        case 7:
            string_rstrip()
        case 8:
            string_removeprefix()
        case 9:
            string_removesuffix()
        case 10:
            string_find()
        case 11:
            string_replace()
        case 12:
            string_count()
        case 13:
            string_join()
        case 14:
            string_isalpha()
        case 15:
            string_isalnum()
        case 16:
            string_isdigit()
        case 17:
            string_startswith()
        case 18:
            string_endswith()
        case _:
            print("Invalid Selection")

# strip() demo
def string_strip():
    print(input_string.strip())

# capitalize() demo
def string_capitalize():
    print(input_string.capitalize())

# title() demo
def string_title():
    print(input_string.title())

# lower() demo
def string_lowercase():
    print(input_string.lower())

# upper() demo
def string_uppercase():
    print(input_string.upper())

# lstrip() demo
def string_lstrip():
    print(input_string.lstrip())

# rstrip() demo
def string_rstrip():
    print(input_string.rstrip())

# removeprefix() demo
def string_removeprefix():
    print(input_string.removeprefix("This"))

# removesuffix() demo
def string_removesuffix():
    print(input_string.removesuffix("string"))

# find() demo
def string_find():
    print(input_string.find("string"))

# replace() demo
def string_replace():
    print(input_string.replace("a sample", "an input"))

# count() demo
def string_count():
    print(input_string.count("is"))

# join() demo
def string_join():
    print(", ".join(my_list))

# startswith() demo
def string_startswith():
    print(input_string.startswith("This"))

# endswith() demo
def string_endswith():
    print(input_string.endswith("string"))

# isalpha() demo
def string_isalpha():
    print(input_string.isalpha())

# isalnum() demo
def string_isalnum():
    print(input_string.isalnum())

# isdigit() demo
def string_isdigit():
    print(input_string.isdigit())

input_selection()