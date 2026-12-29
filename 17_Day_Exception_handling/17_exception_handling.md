# Day 17 - Exception Handling

[<< Day 16](../16_Day_Python_date_time/16_python_datetime.md) | [Day 18 >>](../18_Day_Regular_expressions/18_regular_expressions.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- keep a program running when an error happens
- give a helpful message for each kind of error
- ask again until the input is correct
- report a problem with `raise`

**In this lesson:**

- [Try and Except](#try-and-except)
- [Handling Different Errors](#handling-different-errors)
- [Getting the Error Message](#getting-the-error-message)
- [Else and Finally](#else-and-finally)
- [Asking Again until the Input Is Valid](#asking-again-until-the-input-is-valid)
- [Raising an Exception](#raising-an-exception)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

On Day 15 you learned to read errors. Today you will write programs that keep working when an error happens. An error that happens while a program is running is called an **exception**.

## Try and Except

Put the code that may fail inside `try`. If the error you named happens, Python runs the `except` part instead of stopping:

```py
try:
    age = int(input('Enter your age: '))
    print(f'Next year you will be {age + 1}')
except ValueError:
    print('Please enter a whole number')

print('The program continues')
```

If the user types `ten`:

```text
Enter your age: ten
Please enter a whole number
The program continues
```

When the error happens, Python leaves the `try` part immediately. If there is no error, the `except` part is skipped.

**Try it:** ask for the price of an item and print the cost of 3. Show a clear message if the user types words instead of a number.

## Handling Different Errors

Use one `except` for each kind of error, so that each message is helpful:

```py
def divide(a, b):
    try:
        return int(a) / int(b)
    except ValueError:
        return 'Both values must be whole numbers'
    except ZeroDivisionError:
        return 'Cannot divide by zero'

print(divide('10', '4'))    # 2.5
print(divide('10', 'two'))  # Both values must be whole numbers
print(divide('10', '0'))    # Cannot divide by zero
```

If two errors need the same answer, put them in brackets: `except (ValueError, TypeError):`.

**Try it:** write `price_each(total, count)` for goods sold in packets. It returns the price of one item, and a clear message if the count is zero. Test `(12000, 6)` and `(12000, 0)`. (2000.0 and your message)

## Getting the Error Message

Use `as` to store the exception and see its message:

```py
try:
    print(10 / 0)
except ZeroDivisionError as error:
    print('Something went wrong:', error)
```

```text
Something went wrong: division by zero
```

## Else and Finally

- `else` runs only if there was **no** error.
- `finally` **always** runs, with or without an error. Use it for cleaning up.

```py
def read_number(text):
    try:
        number = int(text)
    except ValueError:
        print('Not a number')
    else:
        print('You entered', number)
    finally:
        print('Finished')

read_number('25')
read_number('abc')
```

```text
You entered 25
Finished
Not a number
Finished
```

## Asking Again until the Input Is Valid

This is one of the most common uses of `try`. The loop repeats until `break` runs:

```py
while True:
    try:
        marks = int(input('Enter your marks: '))
        break
    except ValueError:
        print('That is not a whole number. Try again.')

print('Marks saved:', marks)
```

```text
Enter your marks: abc
That is not a whole number. Try again.
Enter your marks: 75
Marks saved: 75
```

## Raising an Exception

Python cannot know the rules of your program. Use `raise` to report a problem yourself:

```py
def set_marks(marks):
    if marks < 0 or marks > 100:
        raise ValueError('Marks must be between 0 and 100')
    return marks

try:
    set_marks(150)
except ValueError as error:
    print(error)
```

```text
Marks must be between 0 and 100
```

**Try it:** write `set_age(age)`. It raises a `ValueError` if the age is below 0 or above 120. Test it with 150 inside `try`.

## Common Mistakes

**1. Using `except` without naming an error.** It hides every problem, even your own spelling mistakes:

```py
total = 50

try:
    print(totl / 2)
except:
    print('Something went wrong')  # the real problem, a NameError, is hidden
```

```text
Something went wrong
```

Name the error you expect, so that you still see the ones you did not expect.

**2. Putting too much code inside `try`.** Include only the lines that may fail. Then you know where the error came from.

**3. Hiding an error with `pass`.** If you catch an error, do something useful: show a message, ask again, or use another value.

**4. Using `try` when a simple check is enough.** For a missing dictionary key, `get()` is shorter.

## Summary

| Part | When it runs |
| --- | --- |
| `try` | always runs first |
| `except ValueError` | only if that error happens |
| `else` | only if no error happens |
| `finally` | always, at the end |
| `raise ValueError('message')` | when you want to report a problem |

## Exercises

### Level 1

1. Write a program that asks for two numbers and prints their sum. If the user types something that is not a number, print a helpful message.
2. Write a function called safe_divide which takes two numbers and returns the result of dividing them. If the second number is zero, it returns None.
3. Explain the difference between else and finally.

### Level 2

1. Write a function called get_item which takes a list and an index. It returns the item, or the text 'No item at that position' if the index does not exist.
2. Write a program that keeps asking for an age until the user enters a whole number from 0 to 120.
3. The following list contains values of different types. Loop through it, add up everything that can be changed to a whole number, and print a message for each value that cannot:

    ```py
    values = ['10', 'abc', '25', None, 5]
    ```

### Level 3

1. Write a function called withdraw which takes a balance and an amount. Raise a ValueError with a clear message if the amount is negative or greater than the balance. Otherwise, return the new balance. Call the function inside try and show the message to the user.

### Real-Life Practice

1. A shop's prices are `{'soap': 3500, 'rice': 5000}`. Write `get_price(item)` that raises a `KeyError` for an item that is not sold. Catch the error and print a message such as `We do not sell sugar`.
2. A cash machine gives only multiples of 10000 shillings. Write a program that keeps asking for an amount until it is a whole number, a multiple of 10000, and not more than the balance of 150000. Give a different message for each problem.

[<< Day 16](../16_Day_Python_date_time/16_python_datetime.md) | [Day 18 >>](../18_Day_Regular_expressions/18_regular_expressions.md)
