# Day 11 - Functions

[<< Day 10](../10_Day_Loops/10_loops.md) | [Day 12 >>](../12_Day_Modules/12_modules.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- write a function and call it
- give a function information through parameters
- return a result and use it again
- use default values and any number of arguments

**In this lesson:**

- [Creating and Calling a Function](#creating-and-calling-a-function)
- [Parameters and Arguments](#parameters-and-arguments)
- [Returning a Value](#returning-a-value)
- [Keyword Arguments](#keyword-arguments)
- [Default Values](#default-values)
- [Any Number of Arguments](#any-number-of-arguments)
- [Unpacking Arguments](#unpacking-arguments)
- [Passing a Function to a Function](#passing-a-function-to-a-function)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

You have already used built-in functions such as `print()` and `len()`. Today you will write your own. A function lets us write code once and use it many times.

## Creating and Calling a Function

Use `def`, a name, brackets and a colon. The indented code is the body of the function:

```py
def say_hello():
    print('Hello!')

say_hello()
say_hello()
```

```text
Hello!
Hello!
```

Defining a function does not run it. The code runs each time we **call** the function by writing its name with brackets.

## Parameters and Arguments

A **parameter** is a name in the definition. An **argument** is the value we pass when calling the function:

```py
def greet(name):
    print(f'Hello, {name}!')

greet('Amina')
greet('Moses')
```

```text
Hello, Amina!
Hello, Moses!
```

A function can have several parameters. Arguments are matched to them in order:

```py
def describe(name, city):
    print(f'{name} lives in {city}')

describe('Amina', 'Kampala')
```

```text
Amina lives in Kampala
```

**Try it:** write a function that takes an item and a price, and prints a line such as `Soap costs UGX 3500`. Call it for three items.

## Returning a Value

`return` sends a result back, so that we can store it or use it in another calculation:

```py
def add(a, b):
    return a + b

total = add(2, 3)
print(total)          # 5
print(add(10, 5) * 2) # 30
```

`return` also ends the function. No line after it runs:

```py
def has_passed(mark):
    if mark >= 50:
        return True
    return False

print(has_passed(72))  # True
print(has_passed(35))  # False
```

A function can return any data type, including a list:

```py
def find_passes(marks):
    passes = []
    for mark in marks:
        if has_passed(mark):
            passes.append(mark)
    return passes

print(find_passes([72, 35, 50, 88]))  # [72, 50, 88]
```

This example also shows one of our functions calling another.

**Try it:** write a function `get_change(price, paid)` that returns the customer's change. Test it with 3500 and 5000. (1500)

## Keyword Arguments

If we name the arguments, the order does not matter:

```py
describe(city='Entebbe', name='Sarah')
```

```text
Sarah lives in Entebbe
```

## Default Values

A default value is used when no argument is given:

```py
def weight(mass, gravity=9.81):
    return mass * gravity

print(weight(100))        # 981.0
print(weight(100, 1.62))  # 162.0
```

Parameters with defaults must come after those without.

**Try it:** write a function `total_cost(price, quantity=1)`. Test `total_cost(2500)` and `total_cost(2500, 4)`. (2500, 10000)

## Any Number of Arguments

`*args` collects extra arguments into a **tuple**:

```py
def add_all(*numbers):
    total = 0
    for number in numbers:
        total += number
    return total

print(add_all(2, 3))        # 5
print(add_all(2, 3, 5, 7))  # 17
```

`**kwargs` collects extra keyword arguments into a **dictionary**:

```py
def show_details(**details):
    for key, value in details.items():
        print(f'{key}: {value}')

show_details(name='Amina', age=25)
```

```text
name: Amina
age: 25
```

We can choose the names after `*` and `**`. Many programmers use `args` and `kwargs`. Use these only when you need them, because they hide what the function expects.

**Try it:** write a function `average(*marks)`. Test it with 60, 70 and 80. (70.0)

## Unpacking Arguments

When we **call** a function, `*` and `**` do the opposite. They unpack a list or dictionary into separate arguments:

```py
numbers = [4, 6]
print(add(*numbers))  # 10

person = {'name': 'Moses', 'city': 'Jinja'}
describe(**person)
```

```text
10
Moses lives in Jinja
```

The dictionary's keys must match the names of the parameters.

## Passing a Function to a Function

A function is a value too, so we can pass it to another function. Write its name **without** brackets:

```py
def square(number):
    return number * number

def apply(function, value):
    return function(value)

print(apply(square, 3))  # 9
```

You will use this idea again on Day 14.

## Common Mistakes

**1. Printing when you should return.** A function without `return` gives back `None`:

```py
def add_wrong(a, b):
    print(a + b)

result = add_wrong(2, 3)
print(result)
```

```text
5
None
```

**2. Forgetting the brackets.** `say_hello` is the function itself, and `say_hello()` runs it.

**3. Using a variable outside its function.** A variable created inside a function exists only there. Return its value instead:

```py
def calculate():
    answer = 42
    return answer

# print(answer)     # NameError
print(calculate())  # 42
```

**4. Using a list as a default value.** The same list is reused in every call. Use `None` and create the list inside the function:

```py
def collect(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(collect('milk'))   # ['milk']
print(collect('bread'))  # ['bread']
```

## Summary

| Task | Code |
| --- | --- |
| Create a function | `def greet(name):` |
| Call it | `greet('Amina')` |
| Send back a result | `return total` |
| Set a default | `def greet(name='Guest'):` |
| Name the arguments | `describe(name='Amina', city='Kampala')` |
| Accept any number | `def add_all(*numbers):` |
| Accept any named arguments | `def show_details(**details):` |

## Exercises

### Level 1

1. Declare a function _add_two_numbers_. It takes two parameters and it returns a sum.
2. Area of a circle is calculated as follows: area = π x r x r. Write a function that calculates _area_of_circle_.
3. Write a function called add_all_nums which takes arbitrary number of arguments and sums all the arguments. Check if all the list items are number types. If not do give a reasonable feedback.
4. Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32. Write a function which converts °C to °F, _convert_celsius_to_fahrenheit_.
5. Write a function called check_season, it takes a month parameter and returns the season: Autumn, Winter, Spring or Summer.
6. Write a function called calculate_slope which return the slope of a linear equation
7. Quadratic equation is calculated as follows: ax² + bx + c = 0. Write a function which calculates solution set of a quadratic equation, _solve_quadratic_eqn_.
8. Declare a function named print_list. It takes a list as a parameter and it prints out each element of the list.
9. Declare a function named reverse_list. It takes an array as a parameter and it returns the reverse of the array (use loops).

```py
print(reverse_list([1, 2, 3, 4, 5]))
# [5, 4, 3, 2, 1]
print(reverse_list(["A", "B", "C"])) 
# ["C", "B", "A"]
```

10. Declare a function named capitalize_list_items. It takes a list as a parameter and it returns a capitalized list of items
11. Declare a function named add_item. It takes a list and an item parameters. It returns a list with the item added at the end.

```py
food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk'];
print(add_item(food_stuff, 'Meat'))     # ['Potato', 'Tomato', 'Mango', 'Milk','Meat'];
numbers = [2, 3, 7, 9];
print(add_item(numbers, 5))      # [2, 3, 7, 9, 5]

```

12. Declare a function named remove_item. It takes a list and an item parameters. It returns a list with the item removed from it.

```py
food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(remove_item(food_stuff, 'Mango'))  # ['Potato', 'Tomato', 'Milk'];
numbers = [2, 3, 7, 9]
print(remove_item(numbers, 3))  # [2, 7, 9]
```

13. Declare a function named sum_of_numbers. It takes a number parameter and it adds all the numbers in that range.

```py
print(sum_of_numbers(5))  # 15
print(sum_of_numbers(10)) # 55
print(sum_of_numbers(100)) # 5050
```

14. Declare a function named sum_of_odds. It takes a number parameter and it adds all the odd numbers in that range.
15. Declare a function named sum_of_even. It takes a number parameter and it adds all the even numbers in that - range.

### Level 2

1. Declare a function named evens_and_odds . It takes a positive integer as parameter and it counts number of evens and odds in the number.

```py
    print(evens_and_odds(100))
    # The number of odds are 50.
    # The number of evens are 51.
```

1. Call your function factorial, it takes a whole number as a parameter and it return a factorial of the number
1. Call your function _is_empty_, it takes a parameter and it checks if it is empty or not
1. Write different functions which take lists. They should calculate_mean, calculate_median, calculate_mode, calculate_range, calculate_variance, calculate_std (standard deviation).
1. Write a function called _greet_ which takes a default argument, _name_. If no argument is supplied it should print "Hello, Guest!", otherwise it should greet the person by name.

```py
    greet()
    # "Hello, Guest!
    greet("Alice")
    # "Hello, Alice!"
```
1. Create a function called _show_args_ to take an arbitrary number of named arguments and print their names and values.
   ```py
   show_args(name="Alice", age=30, city="New York")
   # Received: name: Alice, age: 30, city: New York
   show_args(name="Bob", pet="Fluffy, the bunny")
   # Received: name: Bob, pet: Fluffy, the bunny
   ```


### Level 3

1. Write a function called is_prime, which checks if a number is prime.
1. Write a functions which checks if all items are unique in the list.
1. Write a function which checks if all the items of the list are of the same data type.
1. Write a function which check if provided variable is a valid python variable
1. Go to the data folder and access the countries-data.py file.

- Create a function called the most_spoken_languages in the world. It should return 10 or 20 most spoken languages in the world in descending order
- Create a function called the most_populated_countries. It should return 10 or 20 most populated countries in descending order.

### Real-Life Practice

1. A rider charges 1000 shillings to start and 500 shillings for each kilometre. Write `fare(distance, start=1000)`. Find the fare for 6 km. At night the start price is 1500: find the fare for 9 km. (4000, 6000)
2. Friends share a bill equally in whole shillings. Write `split_bill(total, people)` that returns each share and the amount left over. Test it with 50000 shillings and 3 people. (16666 and 2)
3. Write `is_strong(password)`. It returns `True` if the password has at least 8 characters and contains at least one digit. Test `'kampala2026'` and `'kampala'`. (True, False)

[<< Day 10](../10_Day_Loops/10_loops.md) | [Day 12 >>](../12_Day_Modules/12_modules.md)
