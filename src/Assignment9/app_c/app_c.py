"""Contains app c for task 3."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

if __name__ == "__main__":
    data = np.random.default_rng(50).random((50, 4))
    df = pd.DataFrame(data, columns=["a", "b", "c", "d"])
    print(df.head())

    df.plot(kind="scatter", x="a", y="b")
    plt.show()
