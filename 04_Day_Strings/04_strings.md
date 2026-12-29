# Day 4 - Strings

[<< Day 3](../03_Day_Operators/03_operators.md) | [Day 5 >>](../05_Day_Lists/05_lists.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- create and join strings
- put values into a sentence with f-strings
- take part of a string by its position
- clean, search and change text

**In this lesson:**

- [Creating a String](#creating-a-string)
- [Joining Strings](#joining-strings)
- [Putting Values into Strings](#putting-values-into-strings)
- [Escape Sequences](#escape-sequences)
- [Getting Characters by Index](#getting-characters-by-index)
- [Slicing Strings](#slicing-strings)
- [String Methods](#string-methods)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

A string is text. Anything inside quotes is a string, including `'25'`.

## Creating a String

Use single or double quotes. They mean the same thing:

```py
language = 'Python'
greeting = "Hello, World!"

print(greeting)       # Hello, World!
print(len(greeting))  # 13
```

Double quotes are helpful when the text contains an apostrophe. Use triple quotes for text on several lines:

```py
message = "I'm learning Python"
print(message)  # I'm learning Python

poem = '''First line
Second line'''
print(poem)
```

```text
I'm learning Python
First line
Second line
```

## Joining Strings

Joining strings with `+` is called **concatenation**. Python does not add a space, so include one yourself:

```py
first_name = 'Amina'
last_name = 'Nakato'
full_name = first_name + ' ' + last_name

print(full_name)  # Amina Nakato
```

## Putting Values into Strings

The easiest way is an **f-string**. Write `f` before the quotes and put variables or calculations inside curly brackets:

```py
name = 'Amina'
radius = 10
area = 3.14159 * radius ** 2

print(f'My name is {name}')           # My name is Amina
print(f'{radius} + 5 = {radius + 5}') # 10 + 5 = 15
print(f'The area is {area:.2f}')      # The area is 314.16
```

`:.2f` means "show two digits after the decimal point".

You may see two older styles in other people's code. They give the same result:

```py
print('My name is {}'.format(name))  # My name is Amina
print('My name is %s' % name)        # My name is Amina
```

**Try it:** store an item `Sugar`, a price of 5000 and a quantity of 3. Print `Sugar x 3 = UGX 15,000`. Hint: `{total:,}` puts commas in a number.

## Escape Sequences

A backslash gives the next character a special meaning:

| Code | Meaning |
| --- | --- |
| `\n` | New line |
| `\t` | Tab |
| `\\` | Backslash |
| `\'` | Single quote |
| `\"` | Double quote |

```py
print('Day\tTopic\n4\tStrings')
print('It\'s easy')
```

```text
Day	Topic
4	Strings
It's easy
```

## Getting Characters by Index

Each character has a position called an **index**. Counting starts at 0. Negative indexes count from the end:

| Character | P | y | t | h | o | n |
| --- | --- | --- | --- | --- | --- | --- |
| Index | 0 | 1 | 2 | 3 | 4 | 5 |
| Negative index | -6 | -5 | -4 | -3 | -2 | -1 |

```py
language = 'Python'

print(language[0])   # P
print(language[1])   # y
print(language[-1])  # n
```

## Slicing Strings

A slice takes part of a string. Write `[start:stop:step]`. The character at `stop` is **not** included:

```py
print(language[0:3])   # Pyt
print(language[3:])    # hon
print(language[-3:])   # hon
print(language[::2])   # Pto
print(language[::-1])  # nohtyP
```

Leaving out `start` begins at the first character, and leaving out `stop` goes to the end. A step of `-1` reverses the string.

**Try it:** the number plate of a car is `'UBA 123X'`. Use indexes to print the first three letters and the last letter. (UBA, X)

## String Methods

A method is a function that belongs to a value. We call it with a dot.

### Changing Case

```py
text = 'thirty days of Python'

print(text.upper())       # THIRTY DAYS OF PYTHON
print(text.lower())       # thirty days of python
print(text.capitalize())  # Thirty days of python
print(text.title())       # Thirty Days Of Python
print(text.swapcase())    # THIRTY DAYS OF pYTHON
```

### Searching

```py
text = 'thirty days of python'

print(text.count('y'))           # 3
print(text.find('y'))            # 5
print(text.rfind('y'))           # 16
print(text.find('z'))            # -1
print(text.startswith('thirty')) # True
print(text.endswith('java'))     # False
```

`find()` gives the first position and `rfind()` gives the last. `index()` and `rindex()` do the same, but raise a `ValueError` when the text is not found.

### Cleaning, Splitting and Joining

```py
print('  Kampala  '.strip())               # Kampala
print('I like tea'.replace('tea', 'milk')) # I like milk
print('red,green,blue'.split(','))         # ['red', 'green', 'blue']
print('I like tea'.split())                # ['I', 'like', 'tea']
print(', '.join(['red', 'green', 'blue'])) # red, green, blue
```

### Checking the Contents

These methods return `True` or `False`:

| Method | Checks that the string has only |
| --- | --- |
| `isalpha()` | letters |
| `isdigit()` | digits |
| `isalnum()` | letters or digits |
| `islower()` | small letters (other characters are ignored) |
| `isupper()` | capital letters (other characters are ignored) |
| `isidentifier()` | characters allowed in a variable name |

```py
print('2026'.isdigit())             # True
print('Python3'.isalpha())          # False
print('first_name'.isidentifier())  # True
print('1st_name'.isidentifier())    # False
```

**Try it:** a form contains the name `'  amina NAKATO '`. Clean it so that it becomes `Amina Nakato`. (`name.strip().title()`)

## Common Mistakes

**1. Expecting a method to change the original string.** Strings are immutable, so a method returns a new string. Store the result:

```py
city = 'kampala'
city.upper()
print(city)  # kampala

city = city.upper()
print(city)  # KAMPALA
```

**2. Using an index that does not exist.** `'Python'` has 6 characters, so its last index is 5:

```py
# print('Python'[6])  # IndexError
print('Python'[5])    # n
```

**3. Forgetting the `f` in an f-string:**

```py
print('Hello {name}')   # Hello {name}
print(f'Hello {name}')  # Hello Amina
```

## Summary

| Task | Code |
| --- | --- |
| Count characters | `len(text)` |
| Insert a value | `f'Hello {name}'` |
| Get one character | `text[0]` |
| Get part of a string | `text[0:3]` |
| Reverse | `text[::-1]` |
| Change case | `text.upper()`, `text.lower()` |
| Find text | `text.find('a')` |
| Replace text | `text.replace('a', 'b')` |
| Split and join | `text.split()`, `' '.join(words)` |

## Exercises

1. Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
2. Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
3. Declare a variable named company and assign it to an initial value "Coding For All".
4. Print the variable company using _print()_.
5. Print the length of the company string using _len()_ method and _print()_.
6. Change all the characters to uppercase letters using _upper()_ method.
7. Change all the characters to lowercase letters using _lower()_ method.
8. Use capitalize(), title(), swapcase() methods to format the value of the string _Coding For All_.
9. Cut(slice) out the first word of _Coding For All_ string.
10. Check if _Coding For All_ string contains a word Coding using the method index, find or other methods.
11. Replace the word coding in the string 'Coding For All' to Python.
12. Change "Python for Everyone" to "Python for All" using the replace method or other methods. 
13. Split the string 'Coding For All' using space as the separator (split()) .
14. "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma.
15. What is the character at index 0 in the string _Coding For All_.
16. What is the last index of the string _Coding For All_.
17. What character is at index 10 in "Coding For All" string.
18. Create an acronym or an abbreviation for the name 'Python For Everyone'.
19. Create an acronym or an abbreviation for the name 'Coding For All'.
20. Use index to determine the position of the first occurrence of C in Coding For All.
21. Use index to determine the position of the first occurrence of F in Coding For All.
22. Use rfind to determine the position of the last occurrence of l in Coding For All People.
23. Use index or find to find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
24. Use rindex to find the position of the last occurrence of the word because in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
25. Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
26. Find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
27. Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
28. Does 'Coding For All' start with a substring _Coding_?
29. Does 'Coding For All' end with a substring _coding_?
30. '&nbsp;&nbsp; Coding For All &nbsp;&nbsp;&nbsp; &nbsp;' &nbsp;, remove the left and right trailing spaces in the given string.
31. Which one of the following variables return True when we use the method isidentifier():
    - 30DaysOfPython
    - thirty_days_of_python
32. The following list contains the names of some of python libraries: ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Join the list with a hash with space string.
33. Use the new line escape sequence to separate the following sentences.
    ```py
    I am enjoying this challenge.
    I just wonder what is next.
    ```
34. Use a tab escape sequence to write the following lines.
    ```py
    Name      Age     Country   City
    Moses     25      Uganda    Kampala
    ```
35. Use the string formatting method to display the following:

```sh
radius = 10
area = 3.14 * radius ** 2
The area of a circle with radius 10 is 314 meters square.
```

36. Make the following using string formatting methods:

```sh
8 + 6 = 14
8 - 6 = 2
8 * 6 = 48
8 / 6 = 1.33
8 % 6 = 2
8 // 6 = 1
8 ** 6 = 262144
```

### Real-Life Practice

1. A customer types the phone number `'0772 123 456'`. Remove the spaces. Then check that the result has only digits and is 10 characters long. (0772123456, True, True)
2. Use `find()` and slicing to separate `'moses@example.com'` into the username and the domain. (moses, example.com)
3. A receipt must hide most of a phone number. Change `'0772123456'` into `*******456`. Hint: `'*' * 7` gives seven stars.

[<< Day 3](../03_Day_Operators/03_operators.md) | [Day 5 >>](../05_Day_Lists/05_lists.md)
