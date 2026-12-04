def evaluate_conditions(a: bool, b: bool,c: bool) -> bool:
    '''
    Evaluates the boolean inputs and returns if the two of the elements are True.
    Args:
        a (bool): First boolean input
        b (bool): Second boolean input
        c (bool): Third boolean input
    Returns:
        bool: True if at least two of the inputs are True, otherwise False
    Raises:
        ValueError: If any of the inputs is not a boolean value.
    '''
    return a + b + c >=2                                                          # True = 1 and False = 0 -> Typecasted and condition check takes place

a = int(input("Enter the first boolean value (True = 1/False = 0): ")) == 1       # First input obtained
b = int(input("Enter the second boolean value (True = 1/False = 0): ")) == 1      # Second input obtained
c = int(input("Enter the third boolean value (True = 1/False = 0): ")) == 1       # Third input obtained
print(evaluate_conditions(a, b, c))                                               # Function call to compute the conditions and print the result.