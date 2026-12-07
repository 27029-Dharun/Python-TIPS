def filter_primes(numbers: list[int]) -> list[int]:
    return [num for num in numbers if is_prime(num)]

def is_prime(n: int) -> bool:
        if n <= 1:
            return False
        
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
            
        return True

def invert_dict(input_dict: dict[any, any]) -> dict[any, list[any]]:
    inverted_dict = {}
    
    for key, value in input_dict.items():
        if value not in inverted_dict:
            inverted_dict[value] = []
        inverted_dict[value].append(key)
    
    return inverted_dict

print("List of primes: ", filter_primes([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))
print("Inverted dictionary: ", invert_dict({'a': 1, 'b': 2, 'c': 1, 'd': 2}))

input()