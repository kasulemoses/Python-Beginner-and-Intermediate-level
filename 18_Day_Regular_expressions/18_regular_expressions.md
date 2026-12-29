# Day 18 - Regular Expressions

[<< Day 17](../17_Day_Exception_handling/17_exception_handling.md) | [Day 19 >>](../19_Day_File_handling/19_file_handling.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- write a pattern that describes text
- find every match in a text
- check that input has the correct form
- take out, replace or split parts of a text

**In this lesson:**

- [A First Example](#a-first-example)
- [Building Patterns](#building-patterns)
- [Examples of Patterns](#examples-of-patterns)
- [Ignoring Capital Letters](#ignoring-capital-letters)
- [Finding the First Match](#finding-the-first-match)
- [Checking a Whole String](#checking-a-whole-string)
- [Capturing Groups](#capturing-groups)
- [Replacing and Splitting](#replacing-and-splitting)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

A regular expression, or **RegEx**, is a pattern that describes text. Use it to find, check or replace text when you know its shape but not its exact content, such as "any phone number" or "any year".

## A First Example

Import the `re` module. `findall()` returns a list of every match:

```py
import re

text = 'We met on 6 December 2019 and again on 8 July 2021.'

print(re.findall(r'\d+', text))    # ['6', '2019', '8', '2021']
print(re.findall(r'\d{4}', text))  # ['2019', '2021']
```

`\d` means "a digit", `+` means "one or more", and `{4}` means "exactly four".

The `r` before the quotes makes a **raw string**, in which a backslash is an ordinary character. Always use it for patterns.

**Try it:** find all the prices in `'Sugar 5000, soap 3500, rice 12000'` and add them up. Remember to change them to numbers. (20500)

## Building Patterns

**What to match:**

| Pattern | Matches |
| --- | --- |
| `cat` | the exact text `cat` |
| `.` | any character except a new line |
| `\d` | a digit |
| `\w` | a letter, digit or underscore |
| `\s` | a space, tab or new line |
| `\D`, `\W`, `\S` | the opposite of `\d`, `\w`, `\s` |
| `[abc]` | one of a, b or c |
| `[a-z]` | any small letter from a to z |
| `[^abc]` | any character except a, b or c |
| `cat\|dog` | `cat` or `dog` |

**How many times:**

| Pattern | Meaning |
| --- | --- |
| `*` | zero or more |
| `+` | one or more |
| `?` | zero or one (optional) |
| `{3}` | exactly 3 |
| `{2,4}` | from 2 to 4 |
| `{2,}` | 2 or more |

**Where:**

| Pattern | Meaning |
| --- | --- |
| `^` | at the start of the text |
| `$` | at the end of the text |
| `\b` | at the edge of a word |

## Examples of Patterns

```py
text = 'Apple and banana are fruits. An apple a day!'

print(re.findall(r'[Aa]pple', text))      # ['Apple', 'apple']
print(re.findall(r'apple|banana', text))  # ['banana', 'apple']
print(re.findall(r'^Apple', text))        # ['Apple']
print(re.findall(r'\ba\w*', text))        # ['and', 'are', 'apple', 'a']
```

The last pattern finds words that start with a small `a`.

`?` makes the character before it optional:

```py
text = 'Write e-mail or email. Both are fine.'
print(re.findall(r'e-?mail', text))  # ['e-mail', 'email']
```

Characters such as `.` and `?` have special meanings. Put a backslash before one to match the character itself:

```py
print(re.findall(r'\d+\.\d+', 'Prices: 2.50 and 10.75'))  # ['2.50', '10.75']
```

## Ignoring Capital Letters

Add `flags=re.I`:

```py
text = 'Python is fun. I love python.'

print(re.findall(r'python', text))              # ['python']
print(re.findall(r'python', text, flags=re.I))  # ['Python', 'python']
```

## Finding the First Match

`search()` looks through the whole text and returns a match object, or `None` if there is no match:

```py
match = re.search(r'\d+', 'Room 25, floor 3')

if match:
    print(match.group())  # 25
    print(match.span())   # (5, 7)
```

`group()` gives the text that matched, and `span()` gives its start and end positions.

`match()` is similar, but it looks only at the **start** of the text:

```py
print(re.match(r'\d+', 'Room 25'))  # None
```

## Checking a Whole String

`fullmatch()` succeeds only if the entire text fits the pattern. This is useful for checking input:

```py
def is_valid_phone(number):
    return re.fullmatch(r'07\d{8}', number) is not None

print(is_valid_phone('0712345678'))   # True
print(is_valid_phone('071234567'))    # False
print(is_valid_phone('0712345678x'))  # False
```

**Try it:** write a function that checks a number plate with three capital letters, a space, three digits and one capital letter. Test `'UBA 123X'` and `'UB 123X'`. (True, False)

## Capturing Groups

Brackets mark the parts you want to take out:

```py
match = re.search(r'(\w+)@(\w+\.\w+)', 'Write to amina@example.com today')

print(match.group())   # amina@example.com
print(match.group(1))  # amina
print(match.group(2))  # example.com
```

**Try it:** take the amount and the name from `'Paid UGX 25,000 to Amina'`. (25,000 and Amina)

## Replacing and Splitting

`sub()` replaces every match, and `split()` cuts the text at each match:

```py
print(re.sub(r'\d', '*', 'PIN: 4821'))          # PIN: ****
print(re.sub(r'%', '', 'I lo%ve te%ach%ing'))   # I love teaching
print(re.split(r'[,;]\s*', 'red, green;blue'))  # ['red', 'green', 'blue']
```

## Common Mistakes

**1. Forgetting the `r` before the pattern.** In a normal string, `'\b'` means a backspace character, so the pattern silently finds nothing.

**2. Using `*` when you mean `+`.** `*` also accepts zero characters, so it gives empty matches:

```py
print(re.findall(r'\d*', 'a1'))  # ['', '1', '']
print(re.findall(r'\d+', 'a1'))  # ['1']
```

**3. Matching too much.** `.*` takes as much text as it can. Add `?` to take as little as possible:

```py
text = '<b>one</b><b>two</b>'

print(re.findall(r'<b>.*</b>', text))   # ['<b>one</b><b>two</b>']
print(re.findall(r'<b>.*?</b>', text))  # ['<b>one</b>', '<b>two</b>']
```

**4. Using RegEx for a simple job.** To find or replace exact text, `in` and `replace()` are easier to read.

## Summary

| Task | Function | Returns |
| --- | --- | --- |
| Find all matches | `re.findall(pattern, text)` | a list |
| Find the first match | `re.search(pattern, text)` | a match object or `None` |
| Match only at the start | `re.match(pattern, text)` | a match object or `None` |
| Check the whole text | `re.fullmatch(pattern, text)` | a match object or `None` |
| Replace | `re.sub(pattern, new, text)` | a string |
| Split | `re.split(pattern, text)` | a list |

## Exercises

### Level 1

 1. What is the most frequent word in the following paragraph?

```py
    paragraph = '''I love teaching. If you do not love teaching what else can you love. I love Python if you do not love something which can give you all the capabilities to develop an application what else can you love.'''
```

```sh
    [
    (6, 'love'),
    (5, 'you'),
    (3, 'can'),
    (2, 'what'),
    (2, 'teaching'),
    (2, 'not'),
    (2, 'else'),
    (2, 'do'),
    (2, 'I'),
    (1, 'which'),
    (1, 'to'),
    (1, 'the'),
    (1, 'something'),
    (1, 'if'),
    (1, 'give'),
    (1, 'develop'),
    (1, 'capabilities'),
    (1, 'application'),
    (1, 'an'),
    (1, 'all'),
    (1, 'Python'),
    (1, 'If')
    ]
```

2. The position of some particles on the horizontal x-axis are -12, -4, -3 and -1 in the negative direction, 0 at origin, 4 and 8 in the positive direction. Extract these numbers from this whole text and find the distance between the two furthest particles.

```py
points = ['-12', '-4', '-3', '-1', '0', '4', '8']
sorted_points =  [-12, -4, -3, -1, 0, 4, 8]
distance = 8 -(-12) # 20
```

### Level 2

1. Write a pattern which identifies if a string is a valid python variable

    ```sh
    is_valid_variable('first_name') # True
    is_valid_variable('first-name') # False
    is_valid_variable('1first_name') # False
    is_valid_variable('firstname') # True
    ```

### Level 3

1. Clean the following text. After cleaning, count three most frequent words in the string.

    ```py
    sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?'''

    print(clean_text(sentence));
    I am a teacher and I love teaching There is nothing as more rewarding as educating and empowering people I found teaching more interesting than any other jobs Does this motivate you to be a teacher
    print(most_frequent_words(cleaned_text)) # [(3, 'I'), (2, 'teaching'), (2, 'teacher')]
    ```

### Real-Life Practice

1. A phone receives this message: `'You have received UGX 50,000 from MOSES. Your balance is UGX 120,000.'` Find both amounts and change them to whole numbers. (`[50000, 120000]`)
2. Hide the phone numbers in `'Call 0772123456 or 0701234567'`. (`Call [hidden] or [hidden]`)
3. Find the dates in `'Exams start on 12/05/2026 and end on 3/6/2026'`. The day and month can have one or two digits. (`['12/05/2026', '3/6/2026']`)

[<< Day 17](../17_Day_Exception_handling/17_exception_handling.md) | [Day 19 >>](../19_Day_File_handling/19_file_handling.md)
