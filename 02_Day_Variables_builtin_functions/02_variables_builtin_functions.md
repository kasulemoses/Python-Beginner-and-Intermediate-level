# Day 2 - Variables and Built-in Functions

[<< Day 1](../readme.md) | [Day 3 >>](../03_Day_Operators/03_operators.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- store information in variables with clear names
- use built-in functions such as `print()`, `len()` and `round()`
- ask the user for information
- check the type of a value and change it

**In this lesson:**

- [Built-in Functions](#built-in-functions)
- [Variables](#variables)
- [Naming Variables](#naming-variables)
- [Several Variables on One Line](#several-variables-on-one-line)
- [Getting Input from the User](#getting-input-from-the-user)
- [Data Types](#data-types)
- [Changing One Type to Another](#changing-one-type-to-another)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

## Built-in Functions

A function is a named piece of code that does a job for us. Python comes with many functions ready to use. We call a function by writing its name followed by brackets, and we put the values it needs inside the brackets. Those values are called **arguments**.

The numbers in this example are marks from three tests:

```py
print('Hello, World!')     # Hello, World!
print(len('Hello'))        # 5
print(max(20, 75, 40))     # 75
print(min(20, 75, 40))     # 20
print(sum([20, 75, 40]))   # 135
print(round(3.14159, 2))   # 3.14
```

`print()` shows a value on the screen, and `len()` counts the characters in a text. To learn what a function does, run `help()` in the Python shell, for example `help(len)`.

**Try it:** three phones cost 450000, 380000 and 520000 shillings. Use built-in functions to print the lowest price, the highest price and the total. (380000, 520000, 1350000)

## Variables

A variable is a name for a value, so that we can use the value again later. We create one with a single equal sign:

```py
first_name = 'Amina'
age = 25
is_married = True

print(first_name)      # Amina
print(age)             # 25
print(len(first_name)) # 5
```

Read `age = 25` as "store 25 in age". We can change the value at any time by assigning again:

```py
age = 26
print(age)  # 26
```

`print()` accepts several arguments and puts a space between them:

```py
print('Name:', first_name, 'Age:', age)  # Name: Amina Age: 26
```

**Try it:** store the name and price of something from a shop, and print a line such as `Item: Soda Price: 1500`. Then change the price and print the line again.

## Naming Variables

- Start with a letter or an underscore, never a number.
- Use only letters, numbers and underscores. Spaces and hyphens are not allowed.
- Capital letters matter: `age` and `Age` are two different variables.
- Do not use Python's reserved words, such as `if`, `for` and `class`. Run `help('keywords')` to see them all.

| Valid | Not valid | Why |
| --- | --- | --- |
| `first_name` | `first-name` | contains a hyphen |
| `num1` | `1num` | starts with a number |
| `capital_city` | `capital city` | contains a space |
| `class_name` | `class` | is a reserved word |

Python programmers write names in **snake_case**: small letters with underscores between words. Choose names that explain the value. `student_age` is better than `x`.

**Try it:** which of these names are not valid? `phone_number`, `2nd_name`, `total-cost`, `class`, `Class1` (`2nd_name`, `total-cost` and `class`)

## Several Variables on One Line

```py
name, country, year = 'Moses', 'Uganda', 2026

print(name)     # Moses
print(country)  # Uganda
print(year)     # 2026
```

The values are matched to the names in order. Use this only for short, related values.

## Getting Input from the User

`input()` shows a message and waits for the user to type something:

```py
city = input('Which city do you live in? ')
print('You live in', city)
```

```text
Which city do you live in? Kampala
You live in Kampala
```

**Try it:** ask for a person's name and district, then print one sentence that uses both.

## Data Types

Every value has a type, and the type decides what we can do with it. `type()` tells us which one it is:

```py
print(type('Amina'))         # <class 'str'>
print(type(10))              # <class 'int'>
print(type(3.14))            # <class 'float'>
print(type(True))            # <class 'bool'>
print(type(1 + 2j))          # <class 'complex'>
print(type([1, 2, 3]))       # <class 'list'>
print(type((1, 2)))          # <class 'tuple'>
print(type({1, 2}))          # <class 'set'>
print(type({'age': 25}))     # <class 'dict'>
```

For now, focus on the first four: text (`str`), whole numbers (`int`), decimal numbers (`float`) and `True`/`False` (`bool`). The others get their own lessons.

## Changing One Type to Another

Changing the type of a value is called **casting**. Use the name of the type you want as a function:

```py
print(float(10))          # 10.0
print(int(9.81))          # 9
print(int('25') + 1)      # 26
print(str(25) + ' years') # 25 years
print(list('abc'))        # ['a', 'b', 'c']
```

`int()` cuts off the decimal part. It does not round.

**Try it:** the price of a soda is stored as text: `price = '3500'`. Print the cost of 2 sodas. What do you get if you forget to cast? (7000, `35003500`)

## Common Mistakes

**1. Forgetting that `input()` always gives text.** Cast it before doing calculations:

```py
birth_year = int(input('Which year were you born? '))
print('Age this year:', 2026 - birth_year)
```

```text
Which year were you born? 2000
Age this year: 26
```

**2. Joining text and a number with `+`:**

```py
# print('Age: ' + 25)    # TypeError
print('Age: ' + str(25)) # Age: 25
print('Age:', 25)        # Age: 25
```

**3. Using `int()` on text that contains a decimal number.** Use `float()` first:

```py
# print(int('10.6'))      # ValueError
print(int(float('10.6'))) # 10
```

## Summary

| Task | Code |
| --- | --- |
| Create a variable | `age = 25` |
| Show a value | `print(age)` |
| Count characters | `len('Amina')` |
| Ask the user | `input('Your name: ')` |
| Find the type | `type(age)` |
| Change the type | `int()`, `float()`, `str()` |

## Exercises

### Level 1

1. Inside 30DaysOfPython create a folder called day_2. Inside this folder create a file named variables.py
2. Write a python comment saying 'Day 2: 30 Days of python programming'
3. Declare a first name variable and assign a value to it
4. Declare a last name variable and assign a value to it
5. Declare a full name variable and assign a value to it
6. Declare a country variable and assign a value to it
7. Declare a city variable and assign a value to it
8. Declare an age variable and assign a value to it
9. Declare a year variable and assign a value to it
10. Declare a variable is_married and assign a value to it
11. Declare a variable is_true and assign a value to it
12. Declare a variable is_light_on and assign a value to it
13. Declare multiple variable on one line

### Level 2

1. Check the data type of all your variables using type() built-in function
2. Using the _len()_ built-in function, find the length of your first name
3. Compare the length of your first name and your last name
4. Declare 5 as num_one and 4 as num_two
5. Add num_one and num_two and assign the value to a variable total
6. Subtract num_two from num_one and assign the value to a variable diff
7. Multiply num_two and num_one and assign the value to a variable product
8. Divide num_one by num_two and assign the value to a variable division
9. Use modulus division to find num_two divided by num_one and assign the value to a variable remainder
10. Calculate num_one to the power of num_two and assign the value to a variable exp
11. Find floor division of num_one by num_two and assign the value to a variable floor_division
12. The radius of a circle is 30 meters.
    1. Calculate the area of a circle and assign the value to a variable name of _area_of_circle_
    2. Calculate the circumference of a circle and assign the value to a variable name of _circum_of_circle_
    3. Take radius as user input and calculate the area.
13. Use the built-in input function to get first name, last name, country and age from a user and store the value to their corresponding variable names
14. Run help('keywords') in Python shell or in your file to check for the Python reserved words or keywords

### Real-Life Practice

1. Write a program that asks for the price of one item and the quantity, then prints the total cost. Test it with a price of 2500 and a quantity of 4. (10000)
2. A car travels 12 km on one litre of fuel. How many litres does it need for a journey of 245 km? Store the values in variables and round the answer to 1 decimal place. (20.4)
3. Write a program that asks for a learner's marks in three subjects, then prints the total and the average. Test it with 65, 72 and 58. (195, 65.0)

[<< Day 1](../readme.md) | [Day 3 >>](../03_Day_Operators/03_operators.md)
