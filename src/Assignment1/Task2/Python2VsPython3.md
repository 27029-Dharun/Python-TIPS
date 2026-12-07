# Python 2 Vs Python 3

Python 2 and Python 3 are two major versions of Python.

Python 2 was released in 2000 and reached End of Life (EOL) by 2020. This means it is no longer maintained or supported.

Python 3 was released in 2008 and is the current version used for modern development.

Although Python 3 was designed to improve Python 2, there are several syntax and behavior differences between them.

## Python 2

```python
print "Hello, World!"
number = raw_input("Enter a number: ")
try "10" > n:
    print "10 is greater than 5"
except Exception, e:
    print "An error occurred:", e
```

## Python 3

```python

print("Hello, World!")
number = int(input("Enter a number: "))
try:
    if int("10") > n:
        print("10 is greater than 5")
except Exception as e:
    print("An error occurred:", e)
```

## Print Statement

In Python 2, `print` is a statement. In Python 3, `print()` is a function and must be enclosed within parentheses.

## Input Function

Python 2 uses `raw_input()` to accept user input as a string. Python 3 uses `input()` for the same purpose.

## Exception Handling

Python 2 uses comma syntax for exceptions, whereas Python 3 uses the `as` keyword.

## Unicode Support

Python 2 does not support Unicode by default but python 3 has unicode support.

## Type Safety

Python 2 allows some comparisons between different datatypes.

```python
# Python 2
"10" > 5
```

Python 3 raises an error for such comparisons, making programs safer and more predictable.

```python
"10" > 5
# TypeError
```
