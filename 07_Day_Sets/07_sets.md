# Day 7 - Sets

[<< Day 6](../06_Day_Tuples/06_tuples.md) | [Day 8 >>](../08_Day_Dictionaries/08_dictionaries.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

- [Creating a Set](#creating-a-set)
- [Adding Items](#adding-items)
- [Removing Items](#removing-items)
- [Combining and Comparing Sets](#combining-and-comparing-sets)
- [Subsets, Supersets and Disjoint Sets](#subsets-supersets-and-disjoint-sets)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

A set is a collection of **unique** items, like a set in mathematics. It has no order, so items have no index. Use a set to remove duplicates or to compare two groups.

When you print a set, your items may appear in a different order from the examples here. That is normal.

## Creating a Set

Use curly brackets. Duplicates are removed automatically:

```py
fruits = {'banana', 'orange', 'mango', 'banana'}

print(len(fruits))        # 3
print('mango' in fruits)  # True
```

For an empty set, use `set()`. Empty curly brackets create a dictionary.

A common use is removing duplicates from a list:

```py
ages = [22, 19, 24, 22, 19]
unique_ages = set(ages)

print(unique_ages)       # {24, 19, 22}
print(len(unique_ages))  # 3
```

## Adding Items

`add()` adds one item. `update()` adds several, from a list, tuple or another set:

```py
fruits.add('lemon')
print(len(fruits))  # 4

fruits.update(['lime', 'apple'])
print(len(fruits))  # 6
```

## Removing Items

```py
fruits.remove('lime')      # raises a KeyError if the item is missing
fruits.discard('cherry')   # does nothing if the item is missing
print(len(fruits))         # 5

item = fruits.pop()        # removes and returns any one item
print(len(fruits))         # 4

fruits.clear()
print(fruits)              # set()
```

We cannot choose which item `pop()` removes, because a set has no order.

## Combining and Comparing Sets

These operations are the main reason to use sets. Imagine two school clubs:

```py
music = {'Amina', 'Moses', 'Sarah'}
drama = {'Sarah', 'John', 'Moses'}
```

**Union:** everyone in either club.

```py
print(music | drama)  # {'Amina', 'Moses', 'Sarah', 'John'}
```

**Intersection:** those in both clubs.

```py
print(music & drama)  # {'Moses', 'Sarah'}
```

**Difference:** those in the first club but not the second. The order matters:

```py
print(music - drama)  # {'Amina'}
print(drama - music)  # {'John'}
```

**Symmetric difference:** those in exactly one club.

```py
print(music ^ drama)  # {'Amina', 'John'}
```

Each symbol has a method that does the same job:

| Operation | Symbol | Method |
| --- | --- | --- |
| Union | `a \| b` | `a.union(b)` |
| Intersection | `a & b` | `a.intersection(b)` |
| Difference | `a - b` | `a.difference(b)` |
| Symmetric difference | `a ^ b` | `a.symmetric_difference(b)` |

All of these create a new set and leave the originals unchanged.

## Subsets, Supersets and Disjoint Sets

```py
numbers = {1, 2, 3, 4, 5, 6}
evens = {2, 4, 6}
odds = {1, 3, 5}

print(evens.issubset(numbers))    # True
print(numbers.issuperset(evens))  # True
print(evens.isdisjoint(odds))     # True
```

- **Subset:** all its items are in the other set.
- **Superset:** it contains all the items of the other set.
- **Disjoint:** the two sets have no items in common.

## Common Mistakes

**1. Using `{}` for an empty set:**

```py
print(type({}))     # <class 'dict'>
print(type(set()))  # <class 'set'>
```

**2. Using an index.** `numbers[0]` raises a `TypeError`, because sets have no positions. To use indexes, convert the set to a list first.

**3. Putting a list inside a set.** Items in a set must be immutable, so use a tuple instead of a list:

```py
# points = {[1, 2], [3, 4]}  # TypeError
points = {(1, 2), (3, 4)}
print(len(points))  # 2
```

## Summary

| Task | Code |
| --- | --- |
| Create an empty set | `set()` |
| Remove duplicates | `set(my_list)` |
| Add | `a.add('x')`, `a.update(['x', 'y'])` |
| Remove | `a.remove('x')`, `a.discard('x')` |
| In either set | `a \| b` |
| In both sets | `a & b` |
| Only in the first | `a - b` |
| In exactly one | `a ^ b` |

## Exercises

```py
# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
ages = [22, 19, 24, 25, 26, 24, 25, 24]
```

### Level 1

1. Find the length of the set it_companies
2. Add 'Twitter' to it_companies
3. Insert multiple IT companies at once to the set it_companies
4. Remove one of the companies from the set it_companies
5. What is the difference between remove and discard

### Level 2

1. Join A and B
2. Find A intersection B
3. Is A subset of B
4. Are A and B disjoint sets
5. Join A with B and B with A
6. What is the symmetric difference between A and B
7. Delete the sets completely

### Level 3

1. Convert the ages to a set and compare the length of the list and the set, which one is bigger?
2. Explain the difference between the following data types: string, list, tuple and set
3. _I am a teacher and I love to inspire and teach people._ How many unique words have been used in the sentence? Use the split methods and set to get the unique words.

[<< Day 6](../06_Day_Tuples/06_tuples.md) | [Day 8 >>](../08_Day_Dictionaries/08_dictionaries.md)
