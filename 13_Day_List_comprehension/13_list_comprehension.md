# Day 13 - List Comprehension and Lambda Functions

[<< Day 12](../12_Day_Modules/12_modules.md) | [Day 14 >>](../14_Day_Higher_order_functions/14_higher_order_functions.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- build a list from another list on one line
- keep only the items you need
- write a small lambda function
- sort records by any value

**In this lesson:**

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

A shop raises every price by 500 shillings. Here is a loop that builds the new list:

```py
prices = [2000, 3500, 5000]

new_prices = []
for price in prices:
    new_prices.append(price + 500)

print(new_prices)  # [2500, 4000, 5500]
```

A list comprehension does the same on one line:

```py
new_prices = [price + 500 for price in prices]
print(new_prices)  # [2500, 4000, 5500]
```

Read it as "give me `price + 500` for each `price` in `prices`". The pattern is `[expression for item in items]`.

It works with any collection:

```py
names = ['amina', 'moses']

print([name.title() for name in names])   # ['Amina', 'Moses']
print([letter for letter in 'Hello'])     # ['H', 'e', 'l', 'l', 'o']
print([(n, n * 10) for n in range(1, 4)]) # [(1, 10), (2, 20), (3, 30)]
```

**Try it:** three items cost 10, 25 and 40 dollars. Use an example rate of 3700 shillings for one dollar to build a list of prices in shillings. (`[37000, 92500, 148000]`)

## Filtering with if

Add `if` at the end to keep only some items:

```py
marks = [45, 82, 67, 30, 91]

print([mark for mark in marks if mark >= 50])                # [82, 67, 91]
print([mark for mark in marks if mark >= 50 and mark < 80])  # [67]
```

**Try it:** phones cost `[450000, 1200000, 380000, 900000]` shillings. List the ones below 500000. (`[450000, 380000]`)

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

**Try it:** sort `[('milk', 2000), ('eggs', 15000), ('bread', 5000)]` by price, with the most expensive first. Hint: `sorted()` also accepts `reverse=True`. (eggs, bread, milk)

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

### Real-Life Practice

1. Get the usernames from `['amina@example.com', 'moses@example.com']`. (`['amina', 'moses']`)
2. A shop's stock is `{'sugar': 15, 'soap': 0, 'rice': 4}`. Build a list of the items that are finished. Hint: loop through `stock.items()`. (`['soap']`)

[<< Day 12](../12_Day_Modules/12_modules.md) | [Day 14 >>](../14_Day_Higher_order_functions/14_higher_order_functions.md)
