# Day 13 - List Comprehension and Lambda Functions

[<< Day 12](../12_Day_Modules/12_modules.md) | [Day 14 >>](../14_Day_Higher_order_functions/14_higher_order_functions.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

- [List Comprehension](#list-comprehension)
- [Filtering with if](#filtering-with-if)
- [Choosing a Value with if and else](#choosing-a-value-with-if-and-else)
- [Flattening a List of Lists](#flattening-a-list-of-lists)
- [Dictionary Comprehension](#dictionary-comprehension)
- [Lambda Functions](#lambda-functions)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

Both topics are shorter ways to write code you already know: a loop that builds a list, and a small function.

## List Comprehension

Here is a loop that builds a list of squares:

```py
squares = []
for number in range(1, 6):
    squares.append(number ** 2)

print(squares)  # [1, 4, 9, 16, 25]
```

A list comprehension does the same on one line:

```py
squares = [number ** 2 for number in range(1, 6)]
print(squares)  # [1, 4, 9, 16, 25]
```

Read it as "give me `number ** 2` for each `number` in the range". The pattern is `[expression for item in items]`.

It works with any collection:

```py
names = ['amina', 'moses']

print([name.title() for name in names])   # ['Amina', 'Moses']
print([letter for letter in 'Hello'])     # ['H', 'e', 'l', 'l', 'o']
print([(n, n * 10) for n in range(1, 4)]) # [(1, 10), (2, 20), (3, 30)]
```

## Filtering with if

Add `if` at the end to keep only some items:

```py
numbers = [-8, -3, 0, 1, 4, 6, 7]

print([n for n in numbers if n % 2 == 0])            # [-8, 0, 4, 6]
print([n for n in numbers if n % 2 == 0 and n > 0])  # [4, 6]
```

## Choosing a Value with if and else

To change each item instead of removing some, put `if`/`else` **before** `for`:

```py
marks = [80, 35, 60]
results = ['Pass' if mark >= 50 else 'Fail' for mark in marks]

print(results)  # ['Pass', 'Fail', 'Pass']
```

## Flattening a List of Lists

Use two `for` parts, in the same order as in a nested loop:

```py
rows = [[1, 2, 3], [4, 5, 6]]
flat = [number for row in rows for number in row]

print(flat)  # [1, 2, 3, 4, 5, 6]
```

## Dictionary Comprehension

Use curly brackets and a `key: value` pair:

```py
words = ['tea', 'milk', 'sugar']
lengths = {word: len(word) for word in words}

print(lengths)  # {'tea': 3, 'milk': 4, 'sugar': 5}
```

## Lambda Functions

A lambda is a small function without a name. These two functions do the same job:

```py
def add(a, b):
    return a + b

add_lambda = lambda a, b: a + b

print(add(2, 3))         # 5
print(add_lambda(2, 3))  # 5
```

The parameters go before the colon. The expression after it is returned automatically, without the word `return`. A lambda can contain only one expression.

If a function needs a name, use `def`. A lambda is useful when another function needs a small function for one job. For example, `sorted()` accepts a `key` function that says what to sort by:

```py
students = [('Amina', 72), ('Moses', 65), ('Sarah', 90)]

by_mark = sorted(students, key=lambda student: student[1])
print(by_mark)  # [('Moses', 65), ('Amina', 72), ('Sarah', 90)]
```

You will use lambdas again on Day 14 with `map()` and `filter()`.

## Common Mistakes

**1. Putting `else` at the end.** A filter has only `if`, and it goes after `for`. When you need `else`, the whole condition goes before `for`.

**2. Writing a comprehension that is too long.** If it is hard to read, use a normal loop.

**3. Using a comprehension only to print.** A comprehension builds a list. If you do not need the list, use a normal loop.

## Summary

| Task | Code |
| --- | --- |
| Build a list | `[n * 2 for n in numbers]` |
| Keep some items | `[n for n in numbers if n > 0]` |
| Choose a value for each item | `['+' if n > 0 else '-' for n in numbers]` |
| Flatten | `[n for row in rows for n in row]` |
| Build a dictionary | `{word: len(word) for word in words}` |
| Small function | `lambda a, b: a + b` |

## Exercises

1. Filter only negative and zero in the list using list comprehension
   ```py
   numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
   ```
2. Flatten the following list of lists to a one dimensional list :

   ```py
   list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]

   output
   [1, 2, 3, 4, 5, 6, 7, 8, 9]
   ```

3. Using list comprehension create the following list of tuples:
   ```py
   [(0, 1, 0, 0, 0, 0, 0),
   (1, 1, 1, 1, 1, 1, 1),
   (2, 1, 2, 4, 8, 16, 32),
   (3, 1, 3, 9, 27, 81, 243),
   (4, 1, 4, 16, 64, 256, 1024),
   (5, 1, 5, 25, 125, 625, 3125),
   (6, 1, 6, 36, 216, 1296, 7776),
   (7, 1, 7, 49, 343, 2401, 16807),
   (8, 1, 8, 64, 512, 4096, 32768),
   (9, 1, 9, 81, 729, 6561, 59049),
   (10, 1, 10, 100, 1000, 10000, 100000)]
   ```
4. Flatten the following list to a new list:
   ```py
   countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
   output:
   [['FINLAND','FIN', 'HELSINKI'], ['SWEDEN', 'SWE', 'STOCKHOLM'], ['NORWAY', 'NOR', 'OSLO']]
   ```
5. Change the following list to a list of dictionaries:
   ```py
   countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
   output:
   [{'country': 'FINLAND', 'city': 'HELSINKI'},
   {'country': 'SWEDEN', 'city': 'STOCKHOLM'},
   {'country': 'NORWAY', 'city': 'OSLO'}]
   ```
6. Change the following list of lists to a list of concatenated strings:
   ```py
   names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
   output
   ['Asabeneh Yetayeh', 'David Smith', 'Donald Trump', 'Bill Gates']
   ```
7. Write a lambda function which can solve a slope or y-intercept of linear functions.

[<< Day 12](../12_Day_Modules/12_modules.md) | [Day 14 >>](../14_Day_Higher_order_functions/14_higher_order_functions.md)
