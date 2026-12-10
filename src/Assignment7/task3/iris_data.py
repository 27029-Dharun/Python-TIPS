"""Demonstrates import of dataset."""

import numpy as np
from sklearn.datasets import load_iris

if __name__ == "__main__":
    data = load_iris()
    feature_names = data.feature_names

    data = data.data
    means = np.mean(data, axis=0)
    stds = np.std(data, axis=0)

    samples = [
        {
            feature: (value - mean) / std
            for feature, value, mean, std in zip(
                feature_names,
                row,
                means,
                stds,
                strict=False,
            )
        }
        for row in data
    ]

print(samples[:3])
