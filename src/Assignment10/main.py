"""Application entry point."""

import numpy as np

from src.TechFellowTools import find_shortest_path, is_graph_connected
from src.TechFellowTools.data_tools import remove_duplicates, remove_missing_values, sort_values
from src.TechFellowTools.math_tools import matrix_multiply, transpose_matrix
from src.TechFellowTools.string_tools import count_vowels, is_palindrome

if __name__ == "__main__":
    collection = [1, 23, 4, 23, 231]
    print(remove_duplicates(collection))
    print(remove_missing_values(collection))
    print(sort_values(collection))

    first_matrix = np.array([[1, 2], [2, 2]])
    second_matrix = np.array([[3, 2], [2, 6]])

    print(transpose_matrix(first_matrix))
    print(matrix_multiply(first_matrix, second_matrix))

    fruit = "Apple"

    if is_palindrome(fruit):
        print(fruit, "is a palindrome")

    else:
        print(fruit, "is not a palindrome")

    print("Number of vowels in", fruit, count_vowels(fruit))

    graph = {
        "A": ["B", "C"],
        "B": ["A", "D"],
        "C": ["A", "D"],
        "D": ["B", "C"],
    }
    print("Shortest path from A to D:", find_shortest_path(graph, "A", "D"))
    print("Is the graph connected?", is_graph_connected(graph))
