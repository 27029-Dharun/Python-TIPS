#Python2
#print "Hello, World!"
#n= raw_input("Enter a number: ")
#try "10" > n:
#    print "10 is greater than 5"
#except Exception, e:
#    print "An error occurred:", e

#Python3
print("Hello, World!")
n = int(input("Enter a number: "))
try:    
    if int("10") > n:
        print("10 is greater than 5")
except Exception as e:
    print("An error occurred:", e)

#Conversion of Python2 code to Python3 code involves:
#1. Changing print statement to print function by adding parentheses.   
#2. Replacing raw_input() with input() to read user input as a string and then converting it to an integer using int().
#3. Updating the syntax of the try-except block to use a colon and proper indentation.
#4. Ensuring that the comparison in the if statement is done between integers by converting the string "10" to an integer using int().
#5. Handling unicodes and bytes carefully, as Python 3 differentiates between them, while Python 2 does not.
