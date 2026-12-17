"""Implementation of higher order functoins."""


def apply_lambda(data: list, functions: list) -> None:
    """Accepts a lamba functoin list and data and executes all the functions."""
    for function in functions:
        print(list(map(function, data)))


def main() -> None:
    """Higher order function demonstration."""
    data = list(range(1, 101))

    lambda_list = [lambda x, incr=incr: x + incr for incr in range(1, 11)]

    apply_lambda(data, lambda_list)


if __name__ == "__main__":
    main()
