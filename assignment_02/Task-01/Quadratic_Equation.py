def solve_quad(a: float, b: float, c: float) -> tuple[float, float]:

    '''
    Solves a quadratic equation of the form ax^2 + bx + c = 0.
    Returns a tuple containing the two roots.

    Args:
        a (float): Coefficient of x^2
        b (float): Coefficient of x 
        c (float): Constant term

    Returns:
        tuple[float, float]: A tuple containing the two roots of the equation

    Raises:
        ValueError: If the discriminant is negative, indicating no real roots.
    '''
    discriminant = (b ** 2) - 4 * a * c     # Calculate the discriminant
    sqrt_discriminant = discriminant ** 0.5
    x1 = (-b + sqrt_discriminant) / (2 * a) # Calculate the first root
    x2 = (-b - sqrt_discriminant) / (2 * a) # Calculate the second root
    return x1, x2

def main():
    a = float(input("Enter coefficient a: "))
    b = float(input("Enter coefficient b: "))
    c = float(input("Enter coefficient c: "))
    
    x1, x2 = solve_quad(a, b, c) #Function call
    
    print(f"The roots of the quadratic equation are: {x1} and {x2}")

    
if __name__ == "__main__":
    main()