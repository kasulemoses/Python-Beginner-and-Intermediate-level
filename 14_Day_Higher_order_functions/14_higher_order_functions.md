# Day 14 - Higher Order Functions

[<< Day 13](../13_Day_List_comprehension/13_list_comprehension.md) | [Day 15 >>](../15_Day_Python_type_errors/15_python_type_errors.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- pass a function to another function
- process lists with `map()`, `filter()` and `reduce()`
- write a function that creates another function
- add behaviour to a function with a decorator

**In this lesson:**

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
prices = [2000, 3500, 5000]

def add_delivery(price):
    return price + 1000

print(list(map(add_delivery, prices)))         # [3000, 4500, 6000]
print(list(map(lambda p: p + 1000, prices)))   # [3000, 4500, 6000]
print(list(map(int, ['10', '20', '30'])))      # [10, 20, 30]
```

**Try it:** the temperatures on three days were `[25, 30, 18]` °C. Use `map()` to change them to °F. Multiply by 9, divide by 5, and add 32. (`[77.0, 86.0, 64.4]`)

## Filter

`filter()` keeps the items for which the function returns `True`:

```py
names = ['Amina', 'Moses', 'Jo', 'Al']

print(list(filter(lambda name: len(name) > 2, names)))  # ['Amina', 'Moses']
print(list(filter(lambda price: price > 3000, prices))) # [3500, 5000]
```

A list comprehension can do the same jobs as `map()` and `filter()`, and many programmers find it easier to read.

**Try it:** keep only the phone numbers that start with `077`: `['0772000001', '0701000002', '0778000003']`. (the first and the third)

## Reduce

`reduce()` combines all the items into **one** value. We import it from `functools`:

```py
from functools import reduce

total = reduce(lambda a, b: a + b, prices)
print(total)  # 10500
```

It works in steps: `2000 + 3500 = 5500`, then `5500 + 5000 = 10500`. For adding, `sum()` is simpler. `reduce()` is useful when there is no ready-made function for the job.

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

**Try it:** write `make_discount(percent)`, which returns a function that lowers a price by that percentage. Use it to create `ten_off`. `ten_off(20000)` should give 18000.0.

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

**Try it:** write a decorator that puts `UGX ` before the value a function returns. Use it on a function that returns 5000. (UGX 5000)

## Common Mistakes

**1. Calling the function while passing it.** `map(add_delivery, prices)` passes the function. `map(add_delivery(), prices)` tries to run it first and fails.

**2. Using a `map()` or `filter()` result twice.** It can be used only once, so store it as a list if you need it again:

```py
new_prices = map(add_delivery, prices)

print(list(new_prices))  # [3000, 4500, 6000]
print(list(new_prices))  # []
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

### Real-Life Practice

1. Three workers sold `[('Amina', 45000), ('Moses', 30000), ('Sarah', 60000)]`. Use `filter()` to keep those who sold at least 40000, `map()` to get their names, and `reduce()` or `sum()` to find the total of their sales. (`['Amina', 'Sarah']`, 105000)
2. Write a decorator `check_amount` for functions that take one amount. If the amount is zero or less, return `'Invalid amount'` without running the function. Use it on a `deposit(amount)` function and test it with 5000 and -200.

[<< Day 13](../13_Day_List_comprehension/13_list_comprehension.md) | [Day 15 >>](../15_Day_Python_type_errors/15_python_type_errors.md)
