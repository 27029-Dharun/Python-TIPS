# The reverse_string function takes a string as input and returns the reversed version of that string without changing its position.
def reverse_string(input_str: str) -> str:
    return input_str[::-1]

#Sentence input is obtained from the user here
String_1 = input("Enter a Sentence: ").strip()

# The sentence is split and converted into an array if strings.
Str_array = String_1.split()

#The array of strings is replaced with its reversed version using the reverse_string function and finally converted to string using .join() method.
for i in range(len(Str_array)):
    Str_array[i] = reverse_string(Str_array[i])

print(" ".join(Str_array))