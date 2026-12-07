# Zen Of Python

## Beautiful is better than ugly

Example

``` python
def calc(x):
    return x * x

def calculate_Square(x):
    return x * x
```

## Explicit is better than implicit

Example

``` python
# Implicit
def greeting(name):
    return f"Hello {name}!"

# Explicit
def greeting(name: str) -> str:  
    return f'Hello, {name}!'
```

## Simple is better than complex

Simple solutions are less likely to have flaws and are easiler to maintain so we must maintain the code to be simple.

## Complex is better than complicated

Even while simplicity is ideal, there are situations in which complexity is required to properly address an issue.

## Flat is better than nested

Reading the nested code is challenging so it is always preferred to use the flat code structure.

## Sparse is better than dense

## Readability counts

Readability is the main objective in python. It is always important to maintain readability in the code. It should be simple enough for others to comprehend.

## Special cases aren't special enough to break the rules

Even if there are any special cases the fundamental ideas of readability and code design shouldn't be compromised.

## Although practicality beats purity

Sometimes during coding all the variables can't be defined in detail. Abstraction to a certain level is permissible with the condition of proper documentation.

## Errors should never pass silently

```python
def read_file(filename):
     try:
          with open(filename, 'r') as file:
            return file.read()
       except FileNotFoundError:
         print(f"Error: The file {filename} was not found.")
      except Exception as e:
           print(f"An error occurred: {e}")
```

## Unless explicitly silenced

Very specific set of errors must be avoided on the condition that the functionality and user experience is not affected at any cost.

## In the face of ambiguity, refuse the temptation to guess

In case of ambiguity, ie. more than one possible outcome, one must not assume the outcome. Instead all the outcomes must be handled or simplification should be done to obtain a single outcome.

## There should be one-- and preferably only one --obvious way to do it

Whenever a problem is approached, all the aspects must be analyzed, but at the end, one final optimal output should be computed and implemented right.

## Although that way may not be obvious at first unless you're Dutch

Practicising makes us better in shortcuts and conventions.

## Now is better than never

Learning the code quality is important and that must never be compromised to timings.

## Although never is often better than right now

Submission of code of low quality is not appreciated. The code can be submitted later instead of submitting a low quality code, and that delay is to only a certaim limit.
