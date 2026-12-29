# Day 15 - Python Errors

[<< Day 14](../14_Day_Higher_order_functions/14_higher_order_functions.md) | [Day 16 >>](../16_Day_Python_date_time/16_python_datetime.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- read an error message and find the line that caused it
- recognise the ten most common errors
- fix a program step by step
- explain the difference between an error and a wrong answer

**In this lesson:**

- [Reading an Error Message](#reading-an-error-message)
- [SyntaxError](#syntaxerror)
- [NameError](#nameerror)
- [TypeError](#typeerror)
- [ValueError](#valueerror)
- [IndexError](#indexerror)
- [KeyError](#keyerror)
- [AttributeError](#attributeerror)
- [ModuleNotFoundError and ImportError](#modulenotfounderror-and-importerror)
- [ZeroDivisionError](#zerodivisionerror)
- [How to Fix Any Error](#how-to-fix-any-error)
- [Errors without a Message](#errors-without-a-message)
- [Summary](#summary)
- [Exercises](#exercises)

Every programmer gets errors. An error message is not a punishment: it tells you what went wrong and where. Learning to read it is one of the most useful skills in programming.

## Reading an Error Message

Save this program as `main.py` and run it:

```python
def divide(total, count):
    return total / count

print(divide(10, 0))
```

Python stops and shows a **traceback**. The exact layout depends on your Python version:

```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print(divide(10, 0))
  File "main.py", line 2, in divide
    return total / count
ZeroDivisionError: division by zero
```

Read it from the **bottom up**:

1. The last line gives the type of error and the reason: something was divided by zero.
2. The lines above it show where it happened: line 2, inside `divide`.
3. The lines above that show how the program got there: line 4 called `divide`.

Each example below shows only the last line of the message.

## SyntaxError

The code breaks Python's writing rules, so the program does not start at all:

```py
print('Hello'
```

```text
SyntaxError: '(' was never closed
```

**Fix:** look for a missing bracket, quote or colon on the line shown, or on the line just before it.

An `IndentationError` is a kind of `SyntaxError`. It means the spaces at the start of a line are wrong.

## NameError

We used a name that Python does not know:

```py
print(student_age)
```

```text
NameError: name 'student_age' is not defined
```

**Fix:** check the spelling and capital letters, and make sure the variable is created before that line.

## TypeError

We used a value of the wrong type:

```py
print('Age: ' + 25)
```

```text
TypeError: can only concatenate str (not "int") to str
```

**Fix:** change the type, for example with `str(25)`. You also get a `TypeError` when you call a function with the wrong number of arguments.

**Try it:** predict the error, run the code, then fix it: `price = '2500'` followed by `print(price + 500)`. (fixed answer: 3000)

## ValueError

The type is right, but the value makes no sense for this job:

```py
print(int('12a'))
```

```text
ValueError: invalid literal for int() with base 10: '12a'
```

**Fix:** check the value before using it. `int()` can only change text that looks like a whole number.

## IndexError

We used a position that does not exist:

```py
numbers = [10, 20, 30]
print(numbers[3])
```

```text
IndexError: list index out of range
```

**Fix:** remember that counting starts at 0, so a list of 3 items ends at index 2.

**Try it:** predict the error, run the code, then fix it to show the last mark: `marks = [70, 65]` followed by `print(marks[2])`. (65)

## KeyError

We used a dictionary key that does not exist:

```py
user = {'name': 'Amina', 'country': 'Uganda'}
print(user['county'])
```

```text
KeyError: 'county'
```

**Fix:** check the spelling, or use `user.get('county')`.

## AttributeError

We used a method or value that this object does not have:

```py
numbers = (1, 2, 3)
numbers.append(4)
```

```text
AttributeError: 'tuple' object has no attribute 'append'
```

**Fix:** check the spelling, and check the type of the value with `type()`.

## ModuleNotFoundError and ImportError

The module does not exist or is not installed:

```py
import maths
```

```text
ModuleNotFoundError: No module named 'maths'
```

The module exists, but the name inside it does not:

```py
from math import squareroot
```

The last line of the message begins with `ImportError: cannot import name 'squareroot' from 'math'`.

**Fix:** check the spelling. The correct names are `math` and `sqrt`.

## ZeroDivisionError

```py
print(10 / 0)
```

```text
ZeroDivisionError: division by zero
```

**Fix:** check that the number is not zero before dividing.

## How to Fix Any Error

1. Read the last line of the message.
2. Go to the line number shown.
3. Print the variables on that line, and their types, to see what they really contain.
4. Change **one** thing and run the program again.

## Errors without a Message

Sometimes a program runs but gives the wrong answer. This is called a **logic error**, and Python cannot find it for you:

```py
marks = [60, 70, 80]
average = sum(marks) / 2  # wrong: there are 3 marks

print(average)  # 105.0
```

Test your program with values for which you already know the answer.

**Try it:** this line should take 10 percent off a price of 20000, but it gives 19990: `print(20000 - 10)`. Correct it. (18000.0)

## Summary

| Error | Usual cause |
| --- | --- |
| `SyntaxError` | missing bracket, quote or colon |
| `NameError` | misspelled or undefined name |
| `TypeError` | wrong type, or wrong number of arguments |
| `ValueError` | right type, but unsuitable value |
| `IndexError` | position does not exist |
| `KeyError` | dictionary key does not exist |
| `AttributeError` | object does not have that method or value |
| `ModuleNotFoundError` | module name is wrong or not installed |
| `ImportError` | name does not exist in the module |
| `ZeroDivisionError` | dividing by zero |

## Exercises

1. Open your Python interactive shell and try all the examples covered in this section.
2. Each line below has one error. Predict the type of error, then run the line to check:

    ```python
    print('Hello)
    int('ten')
    'Kampala'[10]
    len(5)
    {'name': 'Moses'}['age']
    'hello'.uppercase()
    ```

3. Correct each line in question 2 so that it runs.
4. Find and fix the three errors in this program:

    ```python
    prices = ['100', 200, 300]
    total = 0
    for price in prices
        total += price
    print('Total: ' + total)
    ```

### Real-Life Practice

1. A customer types `5,000` as an amount, and the program stops with `ValueError: invalid literal for int() with base 10: '5,000'`. Explain the cause, then change the code so that `amount` becomes 5000:

    ```python
    text = '5,000'
    amount = int(text)
    ```

2. This program should print the average of three sales, 13500.0. It has one error that stops it and one logic error. Find and fix both:

    ```python
    sales = {'Monday': 12000, 'Tuesday': 8500, 'Wednesday': 20000}
    total = sales['Monday'] + sales['tuesday'] + sales['Wednesday']
    print(total / 2)
    ```

[<< Day 14](../14_Day_Higher_order_functions/14_higher_order_functions.md) | [Day 16 >>](../16_Day_Python_date_time/16_python_datetime.md)
