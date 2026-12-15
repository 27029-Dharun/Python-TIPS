"""Basic matrix operations using NumPy."""

import numpy as np

MATRIX_DIM = 2


def add_matrices(first: np.ndarray, second: np.ndarray) -> np.ndarray:
    """Add two matrices with the same shape."""
    if first.shape != second.shape:
        msg = "Matrices must have the same shape."
        raise ValueError(msg)
    return first + second


def subtract_matrices(first: np.ndarray, second: np.ndarray) -> np.ndarray:
    """Subtract the second matrix from the first."""
    if first.shape != second.shape:
        msg = "Matrices must have the same shape."
        raise ValueError(msg)
    return first - second


def elementwise_multiply(first: np.ndarray, second: np.ndarray) -> np.ndarray:
    """Multiply corresponding elements of two same-shaped matrices."""
    if first.shape != second.shape:
        msg = "Matrices must have the same shape."
        raise ValueError(msg)
    return first * second


def matrix_multiply(first: np.ndarray, second: np.ndarray) -> np.ndarray:
    """Perform matrix multiplication."""
    if first.ndim != MATRIX_DIM or second.ndim != MATRIX_DIM:
        msg = "Both inputs must be two-dimensional matrices."
        raise ValueError(msg)
    if first.shape[1] != second.shape[0]:
        msg = "First matrix columns must match second matrix rows."
        raise ValueError(msg)
    return first @ second


def transpose_matrix(matrix: np.ndarray) -> np.ndarray:
    """Return the transpose of a matrix."""
    if matrix.ndim != MATRIX_DIM:
        msg = "Input must be a two-dimensional matrix."
        raise ValueError(msg)
    return matrix.T
