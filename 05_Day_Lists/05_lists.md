# Day 5 - Lists

[<< Day 4](../04_Day_Strings/04_strings.md) | [Day 6 >>](../06_Day_Tuples/06_tuples.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- store several values in a list
- get, change, add and remove items
- sort a list and find its smallest, largest and total
- copy a list safely

**In this lesson:**

- [Creating a List](#creating-a-list)
- [Getting Items by Index](#getting-items-by-index)
- [Slicing Lists](#slicing-lists)
- [Unpacking Lists](#unpacking-lists)
- [Changing and Checking Items](#changing-and-checking-items)
- [Adding Items](#adding-items)
- [Removing Items](#removing-items)
- [Counting and Finding Items](#counting-and-finding-items)
- [Sorting and Reversing](#sorting-and-reversing)
- [Copying a List](#copying-a-list)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

Python has four main types for storing a collection of values:

| Type | Example | Ordered | Can change | Duplicates |
| --- | --- | --- | --- | --- |
| List | `[1, 2]` | Yes | Yes | Yes |
| Tuple | `(1, 2)` | Yes | No | Yes |
| Set | `{1, 2}` | No | Yes | No |
| Dictionary | `{'a': 1}` | Yes | Yes | Keys: no, values: yes |

This lesson covers lists. The others follow on Days 6 to 8.

## Creating a List

Put the items in square brackets, separated by commas:

```py
fruits = ['banana', 'orange', 'mango', 'lemon']
mixed = ['Amina', 25, True]
empty = []

print(fruits)       # ['banana', 'orange', 'mango', 'lemon']
print(len(fruits))  # 4
print(len(empty))   # 0
```

A list can hold any data types, but most lists hold items of one kind.

## Getting Items by Index

Indexes work as they do in strings. The first item is 0, and negative indexes count from the end:

| Item | banana | orange | mango | lemon |
| --- | --- | --- | --- | --- |
| Index | 0 | 1 | 2 | 3 |
| Negative index | -4 | -3 | -2 | -1 |

```py
print(fruits[0])   # banana
print(fruits[2])   # mango
print(fruits[-1])  # lemon
```

**Try it:** four people are in a queue: `['Amina', 'Moses', 'Sarah', 'John']`. Print the first person, the last person, and the number of people. (Amina, John, 4)

## Slicing Lists

A slice gives a new list. The item at the stop index is not included:

```py
print(fruits[1:3])   # ['orange', 'mango']
print(fruits[2:])    # ['mango', 'lemon']
print(fruits[-2:])   # ['mango', 'lemon']
print(fruits[::2])   # ['banana', 'mango']
print(fruits[::-1])  # ['lemon', 'mango', 'orange', 'banana']
```

## Unpacking Lists

Unpacking stores the items in separate variables. A name with `*` collects all the items that are left:

```py
first, second, *rest = fruits

print(first)   # banana
print(second)  # orange
print(rest)    # ['mango', 'lemon']
```

## Changing and Checking Items

```py
fruits[0] = 'avocado'
print(fruits)              # ['avocado', 'orange', 'mango', 'lemon']
print('mango' in fruits)   # True
print('banana' in fruits)  # False
```

## Adding Items

- `append()` adds one item at the end.
- `insert()` adds one item at the index you choose.
- `extend()` adds all the items from another list.

```py
fruits = ['banana', 'orange']

fruits.append('mango')
print(fruits)  # ['banana', 'orange', 'mango']

fruits.insert(1, 'apple')
print(fruits)  # ['banana', 'apple', 'orange', 'mango']

fruits.extend(['lemon', 'lime'])
print(fruits)  # ['banana', 'apple', 'orange', 'mango', 'lemon', 'lime']
```

To join two lists into a **new** list, use `+`:

```py
print(['rice', 'beans'] + ['sugar'])  # ['rice', 'beans', 'sugar']
```

We can also use `*` to unpack lists inside a new one:

```py
morning = ['Amina', 'Moses']
evening = ['Sarah']

print(['Manager', *morning, *evening])  # ['Manager', 'Amina', 'Moses', 'Sarah']
```

**Try it:** start with `['sugar', 'soap']`. Add `'rice'` at the end and `'salt'` at the beginning. (`['salt', 'sugar', 'soap', 'rice']`)

## Removing Items

- `remove()` removes the first item with a given **value**.
- `pop()` removes the item at an **index** and returns it. Without an index, it removes the last item.
- `del` removes an item or a slice by index.
- `clear()` removes every item.

```py
fruits = ['banana', 'apple', 'orange', 'mango', 'lemon', 'lime']

fruits.remove('apple')
print(fruits)      # ['banana', 'orange', 'mango', 'lemon', 'lime']

last = fruits.pop()
print(last)        # lime
print(fruits)      # ['banana', 'orange', 'mango', 'lemon']

del fruits[0]
print(fruits)      # ['orange', 'mango', 'lemon']

fruits.clear()
print(fruits)      # []
```

`del fruits`, without an index, deletes the variable itself.

**Try it:** continue with your shopping list. You have found the soap, so remove it by its value. Then use `pop()` to take the last item, and print it. (rice)

## Counting and Finding Items

```py
ages = [22, 19, 24, 25, 24]

print(ages.count(24))  # 2
print(ages.index(24))  # 2
print(min(ages))       # 19
print(max(ages))       # 25
print(sum(ages))       # 114
```

`index()` gives the position of the first match.

## Sorting and Reversing

`sort()` changes the list itself. `sorted()` leaves the list alone and gives a new one:

```py
ages = [22, 19, 24]

print(sorted(ages))  # [19, 22, 24]
print(ages)          # [22, 19, 24]

ages.sort()
print(ages)          # [19, 22, 24]

ages.sort(reverse=True)
print(ages)          # [24, 22, 19]
```

`reverse()` turns the current order around without sorting:

```py
letters = ['b', 'c', 'a']
letters.reverse()
print(letters)  # ['a', 'c', 'b']
```

**Try it:** the times in a race, in seconds, are `[58.2, 55.9, 61.4, 57.0]`. Print the best time and the three fastest times. (55.9, `[55.9, 57.0, 58.2]`)

## Copying a List

Using `=` gives the same list a second name. Use `copy()` to make a separate list:

```py
numbers = [1, 2, 3]
same_list = numbers
new_list = numbers.copy()

numbers.append(4)

print(same_list)  # [1, 2, 3, 4]
print(new_list)   # [1, 2, 3]
```

## Common Mistakes

**1. Using the length as the last index.** A list of 3 items has indexes 0, 1 and 2:

```py
colors = ['red', 'green', 'blue']

# print(colors[len(colors)])   # IndexError
print(colors[len(colors) - 1]) # blue
print(colors[-1])              # blue
```

**2. Storing the result of a method that changes the list.** `sort()`, `reverse()` and `append()` return `None`:

```py
result = colors.sort()
print(result)  # None
print(colors)  # ['blue', 'green', 'red']
```

**3. Removing an item that is not there.** `remove()` raises a `ValueError`, so check with `in` first.

## Summary

| Task | Code |
| --- | --- |
| Get an item | `fruits[0]` |
| Get several items | `fruits[1:3]` |
| Change an item | `fruits[0] = 'apple'` |
| Add an item | `fruits.append('lime')`, `fruits.insert(1, 'lime')` |
| Remove an item | `fruits.remove('lime')`, `fruits.pop()`, `del fruits[0]` |
| Join lists | `list_one + list_two`, `list_one.extend(list_two)` |
| Sort | `fruits.sort()`, `sorted(fruits)` |
| Copy | `fruits.copy()` |

## Exercises

### Level 1

1. Declare an empty list
2. Declare a list with more than 5 items
3. Find the length of your list
4. Get the first item, the middle item and the last item of the list
5. Declare a list called mixed_data_types, put your(name, age, height, marital status, address)
6. Declare a list variable named it_companies and assign initial values Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon.
7. Print the list using _print()_
8. Print the number of companies in the list
9. Print the first, middle and last company
10. Print the list after modifying one of the companies
11. Add an IT company to it_companies
12. Insert an IT company in the middle of the companies list
13. Change one of the it_companies names to uppercase (IBM excluded!)
14. Join the it_companies with a string '#;&nbsp; '
15. Check if a certain company exists in the it_companies list.
16. Sort the list using sort() method
17. Reverse the list in descending order using reverse() method
18. Slice out the first 3 companies from the list
19. Slice out the last 3 companies from the list
20. Slice out the middle IT company or companies from the list
21. Remove the first IT company from the list
22. Remove the middle IT company or companies from the list
23. Remove the last IT company from the list
24. Remove all IT companies from the list
25. Destroy the IT companies list
26. Join the following lists:

    ```py
    front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
    back_end = ['Node','Express', 'MongoDB']
    ```

27. After joining the lists in question 26. Copy the joined list and assign it to a variable full_stack, then insert Python and SQL after Redux.

### Level 2

1. The following is a list of 10 students ages:

```sh
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
```

- Sort the list and find the min and max age
- Add the min age and the max age again to the list
- Find the median age (one middle item or two middle items divided by two)
- Find the average age (sum of all items divided by their number )
- Find the range of the ages (max minus min)
- Compare the value of (min - average) and (max - average), use _abs()_ method

1. Find the middle country(ies) in the [countries list](../data/countries.py)
1. Divide the countries list into two equal lists if it is even if not one more country for the first half.
1. ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']. Unpack the first three countries and the rest as scandic countries.
1. names = ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland', 'Estonia', 'Russia']. Unpack the first five countries and store them in a variable nordic_countries, store Estonia and Russia in es and ru respectively.

### Real-Life Practice

1. A shop's sales for one week are 45000, 52000, 38000, 60000, 75000, 90000 and 30000 shillings. Find the total, the average to 2 decimal places, and the best day's sales. (390000, 55714.29, 90000)
2. The queue at a clinic is `['Okello', 'Nambi']`. Kato and Achieng join the end. The first person is served and leaves. Then an emergency patient, Joy, goes to the front. Print the queue. (`['Joy', 'Nambi', 'Kato', 'Achieng']`)

[<< Day 4](../04_Day_Strings/04_strings.md) | [Day 6 >>](../06_Day_Tuples/06_tuples.md)
