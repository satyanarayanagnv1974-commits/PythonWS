input_str = input("Enter a string:::: ")
originalstr = f"{input_str}"
char_array = list(originalstr)
reversed_arr = []
for i in range(len(char_array) - 1, -1, -1):
        reversed_arr.append(char_array[i])
        newstr = "".join(reversed_arr)
print(originalstr)
print(char_array)
print(newstr)      
if originalstr == newstr:
    print("Palindrome")
else:
      print("Not Palindrome")
      