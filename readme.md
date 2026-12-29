# 30 Days of Python

A beginner's course in 30 lessons. Each lesson has short explanations, examples you can run, and practice tasks. Take the time you need: finishing a lesson well matters more than finishing it in one day.

| Day | Topic |
| --- | --- |
| 01 | [Introduction](#day-1---introduction) |
| 02 | [Variables, Built-in Functions](./02_Day_Variables_builtin_functions/02_variables_builtin_functions.md) |
| 03 | [Operators](./03_Day_Operators/03_operators.md) |
| 04 | [Strings](./04_Day_Strings/04_strings.md) |
| 05 | [Lists](./05_Day_Lists/05_lists.md) |
| 06 | [Tuples](./06_Day_Tuples/06_tuples.md) |
| 07 | [Sets](./07_Day_Sets/07_sets.md) |
| 08 | [Dictionaries](./08_Day_Dictionaries/08_dictionaries.md) |
| 09 | [Conditionals](./09_Day_Conditionals/09_conditionals.md) |
| 10 | [Loops](./10_Day_Loops/10_loops.md) |
| 11 | [Functions](./11_Day_Functions/11_functions.md) |
| 12 | [Modules](./12_Day_Modules/12_modules.md) |
| 13 | [List Comprehension and Lambda Functions](./13_Day_List_comprehension/13_list_comprehension.md) |
| 14 | [Higher Order Functions](./14_Day_Higher_order_functions/14_higher_order_functions.md) |
| 15 | [Python Errors](./15_Day_Python_type_errors/15_python_type_errors.md) |
| 16 | [Date and Time](./16_Day_Python_date_time/16_python_datetime.md) |
| 17 | [Exception Handling](./17_Day_Exception_handling/17_exception_handling.md) |
| 18 | [Regular Expressions](./18_Day_Regular_expressions/18_regular_expressions.md) |
| 19 | [File Handling](./19_Day_File_handling/19_file_handling.md) |
| 20 | [Python Package Manager](./20_Day_Python_package_manager/20_python_package_manager.md) |
| 21 | [Classes and Objects](./21_Day_Classes_and_objects/21_classes_and_objects.md) |
| 22 | [Web Scraping](./22_Day_Web_scraping/22_web_scraping.md) |
| 23 | [Virtual Environments](./23_Day_Virtual_environment/23_virtual_environment.md) |
| 24 | [Statistics and NumPy](./24_Day_Statistics/24_statistics.md) |
| 25 | [Pandas](./25_Day_Pandas/25_pandas.md) |
| 26 | [Python for the web with FastAPI](./26_Day_Python_web/26_python_web.md) |
| 27 | [Python with MongoDB](./27_Day_Python_with_mongodb/27_python_with_mongodb.md) |
| 28 | [APIs](./28_Day_API/28_API.md) |
| 29 | [Building an API](./29_Day_Building_API/29_building_API.md) |
| 30 | [Conclusions](./30_Day_Conclusions/30_conclusions.md) |

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

Older versions of these lessons in other languages: [Arabic](./Arabic/readme.md), [Chinese](./Chinese/README.md), [French](./French/README_fr.md), [German](./German/readme.md), [Greek](./Greek/readme.md), [Korean](./Korean/readme_ko.md), [Persian](./Persain/readme.md), [Portuguese](./Portuguese/README.md), [Russian](./Russian/readme.md), [Spanish](./Spanish/readme.md), [Ukrainian](./Ukrainian/readme.md), [Uzbek](./Uzbek).

---

# Day 1 - Introduction

[Day 2 >>](./02_Day_Variables_builtin_functions/02_variables_builtin_functions.md)

**After this lesson, you can:**

- install Python and a code editor
- use the Python shell as a calculator
- write, save and run a Python program
- read a simple error message and fix the mistake
- name the main data types and check the type of a value

**In this lesson:**

- [What is Python?](#what-is-python)
- [Installing Python](#installing-python)
- [The Python Shell](#the-python-shell)
- [Your First Mistake](#your-first-mistake)
- [Setting Up a Code Editor](#setting-up-a-code-editor)
- [Your First Program](#your-first-program)
- [Comments](#comments)
- [Indentation](#indentation)
- [Data Types](#data-types)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

## What is Python?

A **program** is a list of instructions for a computer. **Python** is a language for writing those instructions. The computer follows them one at a time, from top to bottom.

Here is a complete program that works out change at a shop:

```py
price = 3500
paid = 5000

print('Change:', paid - price)  # Change: 1500
```

You can probably guess what each line does. That is why Python is a good first language: it reads almost like English.

People use Python to build websites, analyse data, automate boring office work, and create artificial intelligence. It is free. Guido van Rossum released it in 1991 and named it after a comedy show, *Monty Python's Flying Circus*, not after the snake.

## Installing Python

1. Go to [python.org/downloads](https://www.python.org/downloads/) and download Python for your computer.
2. Open the downloaded file and follow the steps. On Windows, if you see a box named **Add python.exe to PATH**, tick it.
3. Open a terminal. This is a window where you type commands:
   - **Windows:** open the Start menu and search for **Terminal** or **Command Prompt**.
   - **macOS:** press `Command + Space` and search for **Terminal**.
4. Check that Python is installed.

**Windows:**

```sh
py --version
```

**macOS:**

```sh
python3 --version
```

You should see a version number, such as `Python 3.14.2`. For this course, you need version 3.10 or newer.

> **Remember your command.** On Windows it is `py`, and on macOS it is `python3`. When a later lesson says `python`, type the one for your computer.

## The Python Shell

The **shell** runs one line at a time and shows the answer immediately. It is good for quick experiments. Type `py` or `python3` in the terminal and press Enter. You will see `>>>`, which means Python is waiting for you.

Type only the part after `>>>`:

```pycon
>>> 2 + 3
5
>>> 5000 - 3500
1500
>>> 'I am learning Python'
'I am learning Python'
```

Text must be inside quotes. To leave the shell, type `exit()` and press Enter.

### Calculating

| Symbol | Meaning | Example | Result |
| --- | --- | --- | --- |
| `+` | add | `7 + 2` | `9` |
| `-` | subtract | `7 - 2` | `5` |
| `*` | multiply | `7 * 2` | `14` |
| `/` | divide | `7 / 2` | `3.5` |
| `**` | power | `7 ** 2` | `49` |
| `//` | divide and drop the remainder | `7 // 2` | `3` |
| `%` | remainder only | `7 % 2` | `1` |

The last two are useful in daily life. Suppose 50 learners travel in taxis that carry 14 people each:

```pycon
>>> 50 // 14
3
>>> 50 % 14
8
```

Three taxis are full, and 8 learners are left over, so they need a fourth taxi.

**Try it:** use the shell to answer these.

1. A chapati costs 1,000 shillings. How much do 12 cost? (12000)
2. You share 20,000 shillings equally among 3 people, in whole shillings. How much does each person get, and how much is left? (6666, 2)

## Your First Mistake

Everyone makes mistakes when programming. Here we type `x` for multiply:

```text
>>> 3 x 4
SyntaxError: invalid syntax
```

Python stops and tells you that it does not understand the line. A `SyntaxError` means that the line breaks Python's writing rules. The correct symbol is `*`:

```pycon
>>> 3 * 4
12
```

A mistake in a program is called a **bug**, and fixing it is called **debugging**. An error message is help, not a punishment. You will learn to read each kind of error on Day 15.

## Setting Up a Code Editor

The shell forgets your work when you close it. To keep a program, write it in a file with a **code editor**. This course uses Visual Studio Code, which is free.

1. Download it from [code.visualstudio.com](https://code.visualstudio.com/) and install it.
2. Create a folder on your desktop named `30DaysOfPython`.
3. In VS Code, choose **File > Open Folder** and select that folder.
4. Open the **Extensions** panel on the left, search for **Python**, and install the one made by Microsoft.

## Your First Program

1. In VS Code, choose **File > New File** and name it `helloworld.py`. Every Python file name ends in `.py`.
2. Type this code. Typing it yourself teaches you more than copying it:

```py
print('Hello, World!')  # Hello, World!
print('My name is Amina')  # My name is Amina
print('2 + 3 =', 2 + 3)  # 2 + 3 = 5
```

3. Save the file with `Ctrl + S` on Windows, or `Command + S` on macOS.
4. Choose **Terminal > New Terminal**, then run the program.

**Windows:**

```sh
py helloworld.py
```

**macOS:**

```sh
python3 helloworld.py
```

You will see:

```text
Hello, World!
My name is Amina
2 + 3 = 5
```

The shell shows every answer by itself. In a file, you must use `print()` to see a result.

**Try it:** change the program so that it prints your own name, your district, and the number of days in 4 weeks. Save it and run it again.

## Comments

Python ignores everything after a `#`. This text is called a **comment**. Use it to explain your code to people:

```py
# Work out the cost of a week of transport
fare = 2000
trips = 10
print(fare * trips)  # 20000
```

In these lessons, a comment beside `print()` shows the result you should see. You do not need to type it.

## Indentation

Indentation means the spaces at the start of a line. In Python, spaces have a meaning, so do not add them without a reason:

```python
print('First line')
    print('Second line')
```

```text
IndentationError: unexpected indent
```

Remove the spaces before the second `print` to fix it. On Day 9 you will learn when to indent.

## Data Types

Every value has a type. Imagine a form for a new learner:

| Information | Value | Type | Name in Python |
| --- | --- | --- | --- |
| Name | `'Amina'` | text, called a string | `str` |
| Age | `16` | whole number, called an integer | `int` |
| Height in metres | `1.58` | decimal number, called a float | `float` |
| Has paid fees | `True` | true or false, called a boolean | `bool` |

Use `type()` to check the type of a value:

```py
print(type('Amina'))  # <class 'str'>
print(type(16))       # <class 'int'>
print(type(1.58))     # <class 'float'>
print(type(True))     # <class 'bool'>
```

Some types hold several values. You only need to recognise them today:

| Type | Example | Used for |
| --- | --- | --- |
| list | `['Maths', 'Biology']` | items that can change |
| tuple | `('Kampala', 'Uganda')` | items that stay the same |
| set | `{'red', 'green'}` | items with no repeats |
| dictionary | `{'name': 'Amina', 'age': 16}` | labels with values |

Python also has complex numbers, such as `1 + 3j`, which are used in advanced mathematics.

**Try it:** predict the type of each value, then check it with `type()`: `25`, `'25'`, `25.0`, `False`. (int, str, float, bool)

## Common Mistakes

**1. Forgetting the quotes around text.** `print(Hello)` gives a `NameError`, because Python thinks `Hello` is the name of something. Write `print('Hello')`.

**2. Using a capital letter in `print`.** `Print('Hello')` also gives a `NameError`. Capital letters matter in Python.

**3. Writing commas in numbers.** Python does not read `5,000` as five thousand:

```py
print(5,000 + 1)  # 5 1
print(5000 + 1)   # 5001
```

**4. Running the file from the wrong folder.** If the terminal says `No such file or directory`, open the folder that contains your file in VS Code, then open a new terminal.

## Summary

| Task | How |
| --- | --- |
| Open the shell | `py` (Windows) or `python3` (macOS) |
| Leave the shell | `exit()` |
| Run a file | `py helloworld.py` or `python3 helloworld.py` |
| Show a result | `print('Hello')` |
| Write a comment | `# text` |
| Check a type | `type('Amina')` |

## Exercises

### Level 1

1. Check the Python version you are using
2. Open the Python shell and do the following operations. The operands are 3 and 4.
   - addition (+)
   - subtraction (-)
   - multiplication (\*)
   - modulus (%)
   - division (/)
   - exponential (\*\*)
   - floor division operator (//)
3. Write strings on the Python shell. The strings are the following:
   - Your name
   - Your family name
   - Your country
   - I am enjoying 30 days of python
4. Check the data types of the following data:
   - 10
   - 9.8
   - 3.14
   - 4 - 4j
   - ['Moses', 'Python', 'Uganda']
   - Your name
   - Your family name
   - Your country
5. A trader buys a bunch of matooke for 18,000 shillings and sells it for 25,000 shillings. Use Python to find the profit on 6 bunches. (42000)

### Level 2

1. Create a folder named day_1 inside the 30DaysOfPython folder. Inside day_1, create a Python file named helloworld.py and repeat questions 1, 2, 3 and 4 of Level 1. For question 1, write the version in a comment. Remember to use `print()` in a Python file. Then run the file.
2. This program has three mistakes. Find and fix them:

    ```python
    Print('Welcome to my shop')
    print('Total:' 3 x 2500)
    ```

### Level 3

1. Write an example of each Python data type: integer, float, complex, string, boolean, list, tuple, set and dictionary.
2. Find the [Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance) between (2, 3) and (10, 8). This is the length of the straight line between the two points: subtract the x values, subtract the y values, square both results, add them, and find the square root. In Python, `** 0.5` gives a square root. (9.43, to 2 decimal places)

[Day 2 >>](./02_Day_Variables_builtin_functions/02_variables_builtin_functions.md)
