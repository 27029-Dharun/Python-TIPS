"""."""

import numpy as np
from sklearn.datasets import load_iris


def z_std(data: list[list[int]], feat: list[str]) -> list[dict]:
    """Returns list[dict] with each sample and its defined features.

    This function obtains a 2D array with row as samples and column as features
    and returns a well defined dictionary containing the data mapped to the
    feature in each sample

    Args:
        data (list[list[int]]): 2D array containing features
        feat (list[str]): array containing the feature names

    Returns:
        list[dict]: Features mapped with z-standardized value for each sample
    """
    mean_arr = np.mean(data, axis=0)
    sigma_arr = np.std(data, axis=0)
    res = {}
    for i in range(len(data)):
        res.update({feat[j]: [float(data[i][j] - mean_arr[j] / sigma_arr[j])]
                    for j in range(len(feat))})
    return res


def create_dict(samples: list[list[int]], feat: list[str]) -> list[dict]:
    """Returns list[dict] with each sample and its defined features.

    This function obtains a 2D array with row as samples and column as features
    and returns a well defined dictionary containing the data mapped to the
    feature in each sample

    Args:
        samples (list[list[int]]): 2D array containing features
        feat (list[str]): array containing the feature names

    Returns:
        list[dict]: Features mapped with values for each sample
    """
    return [{feat[j]: float(samples[i][j])
            for j in range(4)} for i in range(len(samples))]


if __name__ == "__main__":
    iris = load_iris()
    data = iris.data
    feature_names = iris.feature_names
    output_dict = create_dict(data, feature_names)
    print(output_dict)  # noqa: T201
    print(z_std(data, feature_names))  # noqa: T201
