# Day 14 - Higher Order Functions

[<< Day 13](../13_Day_List_comprehension/13_list_comprehension.md) | [Day 15 >>](../15_Day_Python_type_errors/15_python_type_errors.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

- [Passing a Function](#passing-a-function)
- [Map](#map)
- [Filter](#filter)
- [Reduce](#reduce)
- [Returning a Function](#returning-a-function)
- [Decorators](#decorators)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

In Python, a function is a value. We can store it in a variable, pass it to another function, or return it. A function that takes or returns another function is called a **higher order function**.

## Passing a Function

You saw this on Day 11. Write the function's name without brackets:

```py
def shout(text):
    return text.upper()

def whisper(text):
    return text.lower()

def speak(style, text):
    return style(text)

print(speak(shout, 'Hello'))    # HELLO
print(speak(whisper, 'Hello'))  # hello
```

## Map

`map()` runs a function on every item. Use `list()` to see the results:

```py
numbers = [1, 2, 3, 4, 5]

def square(number):
    return number ** 2

print(list(map(square, numbers)))              # [1, 4, 9, 16, 25]
print(list(map(lambda n: n ** 2, numbers)))    # [1, 4, 9, 16, 25]
print(list(map(int, ['10', '20', '30'])))      # [10, 20, 30]
```

## Filter

`filter()` keeps the items for which the function returns `True`:

```py
names = ['Amina', 'Moses', 'Jo', 'Al']

print(list(filter(lambda name: len(name) > 2, names)))  # ['Amina', 'Moses']
print(list(filter(lambda n: n % 2 == 0, numbers)))      # [2, 4]
```

A list comprehension can do the same jobs as `map()` and `filter()`, and many programmers find it easier to read.

## Reduce

`reduce()` combines all the items into **one** value. We import it from `functools`:

```py
from functools import reduce

product = reduce(lambda a, b: a * b, numbers)
print(product)  # 120
```

It works in steps: `1 * 2 = 2`, then `2 * 3 = 6`, then `6 * 4 = 24`, then `24 * 5 = 120`. For adding, `sum()` is simpler.

## Returning a Function

A function can create another function and return it:

```py
def make_multiplier(factor):
    def multiply(number):
        return number * factor
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))  # 10
print(triple(5))  # 15
```

`make_multiplier()` has finished, but `multiply` still remembers its `factor`. An inner function that remembers values from the function around it is called a **closure**.

## Decorators

A decorator adds something to a function without changing the function's own code. It takes a function and returns a new one:

```py
def uppercase(function):
    def wrapper():
        return function().upper()
    return wrapper

def greeting():
    return 'Welcome to Python'

greeting = uppercase(greeting)
print(greeting())  # WELCOME TO PYTHON
```

The `@` symbol is a shorter way to write `greeting = uppercase(greeting)`:

```py
@uppercase
def farewell():
    return 'See you tomorrow'

print(farewell())  # SEE YOU TOMORROW
```

### Decorating a Function with Parameters

Use `*args` and `**kwargs`, so that the wrapper accepts any arguments and passes them on:

```py
def announce(function):
    def wrapper(*args, **kwargs):
        print(f'Running {function.__name__}')
        return function(*args, **kwargs)
    return wrapper

@announce
def add(a, b):
    return a + b

print('Result:', add(2, 3))
```

```text
Running add
Result: 5
```

### Using Several Decorators

The decorator closest to the function is applied first:

```py
def split_words(function):
    def wrapper():
        return function().split()
    return wrapper

@split_words
@uppercase
def message():
    return 'learn python'

print(message())  # ['LEARN', 'PYTHON']
```

## Common Mistakes

**1. Calling the function while passing it.** `map(square, numbers)` passes the function. `map(square(), numbers)` tries to run it first and fails.

**2. Using a `map()` or `filter()` result twice.** It can be used only once, so store it as a list if you need it again:

```py
squares = map(square, [1, 2])

print(list(squares))  # [1, 4]
print(list(squares))  # []
```

**3. Forgetting to return in a wrapper.** Without `return`, the decorated function gives back `None`.

## Summary

| Tool | What it does | Result |
| --- | --- | --- |
| `map(function, items)` | changes every item | same number of items |
| `filter(function, items)` | keeps some items | the same number or fewer |
| `reduce(function, items)` | combines the items | one value |
| Closure | an inner function that remembers outer values | a function |
| Decorator | adds behaviour to a function | a function |

## Exercises

```py
countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```

### Level 1

1. Explain the difference between map, filter, and reduce.
2. Explain the difference between higher order function, closure and decorator
3. Define a function with def, then use it with map, filter or reduce. See the examples.
4. Use for loop to print each country in the countries list.
5. Use for to print each name in the names list.
6. Use for to print each number in the numbers list.

### Level 2

1. Use map to create a new list by changing each country to uppercase in the countries list
1. Use map to create a new list by changing each number to its square in the numbers list
1. Use map to change each name to uppercase in the names list
1. Use filter to filter out countries containing 'land'.
1. Use filter to filter out countries having exactly six characters.
1. Use filter to filter out countries containing six letters and more in the country list.
1. Use filter to filter out countries starting with an 'E'
1. Use map, filter and reduce together: square the numbers, keep only the even squares, and add them up
1. Declare a function called get_string_lists which takes a list as a parameter and then returns a list containing only string items.
1. Use reduce to sum all the numbers in the numbers list.
1. Use reduce to concatenate all the countries and to produce this sentence: Estonia, Finland, Sweden, Denmark, Norway, and Iceland are north European countries
1. Declare a function called categorize_countries that returns a list of countries with some common pattern (you can find the [countries list](../data/countries.py) in this repository) (eg 'land', 'ia', 'island', 'stan').
1. Create a function returning a dictionary, where keys stand for starting letters of countries and values are the number of country names starting with that letter.
2. Declare a get_first_ten_countries function - it returns a list of first ten countries from the countries.py list in the data folder.
1. Declare a get_last_ten_countries function that returns the last ten countries in the countries list.

### Level 3

1. Use the [countries-data.py](../data/countries-data.py) file and follow the tasks below:
   - Sort countries by name, by capital, by population
   - Sort out the ten most spoken languages by location.
   - Sort out the ten most populated countries.

[<< Day 13](../13_Day_List_comprehension/13_list_comprehension.md) | [Day 15 >>](../15_Day_Python_type_errors/15_python_type_errors.md)
