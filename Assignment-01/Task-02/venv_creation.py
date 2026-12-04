#Python venv
#A venv in python is an isolated environment that allows us to create and run different versions of Python and their associated packages 
#without interfering with each other. It helps to manage dependencies and avoid conflicts between different projects.
#Creating a venv in python
# 1. Open a terminal or command prompt.
# 2. Navigate to the directory where you want to create the venv.   
# 3. Run the following command to create a venv:
#    python -m venv env_name
# Replace "env_name" with the desired name for your venv.
# 4. If a specific version of Python is required, you can specify it using the --python flag:
#    python -3.xx -m venv env_name
# Replace "3.xx" with the desired version of Python.
# 5. After running the command, a new directory named "env_name" will be created in your current directory, containing the isolated
# Python environment.
# 6. After creation of venv, activation of the venv is required to use it. The activation command varies based on the operating system:
#     env_name\Scripts\activate

n = int(input("Enter a number: "))
sum = 0
for i in range(1, n + 1):
    print(i)    
    sum += i
print(f"The sum of numbers from 1 to {n} is: {sum}")


#Terminal Output:
# C:\Users\jayanth.prathab\Documents\26040-Jayanth_TIPS_Python\Assignment-01\Task-02>environment_1\Scripts\activate

# (environment_1) C:\Users\jayanth.prathab\Documents\26040-Jayanth_TIPS_Python\Assignment-01\Task-02>py venv_creation.py
# Enter a number: 5
# 1
# 2
# 3
# 4
# 5
# The sum of numbers from 1 to 5 is: 15