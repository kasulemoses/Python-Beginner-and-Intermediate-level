# Day 6 - Tuples

[<< Day 5](../05_Day_Lists/05_lists.md) | [Day 7 >>](../07_Day_Sets/07_sets.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- create tuples and get their items
- unpack a tuple into variables
- explain why a tuple cannot be changed
- choose between a list and a tuple

**In this lesson:**

- [Creating a Tuple](#creating-a-tuple)
- [Getting Items](#getting-items)
- [Unpacking a Tuple](#unpacking-a-tuple)
- [Counting and Finding Items](#counting-and-finding-items)
- [Joining Tuples](#joining-tuples)
- [Changing a Tuple](#changing-a-tuple)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [When to Use a List or a Tuple](#when-to-use-a-list-or-a-tuple)
- [Exercises](#exercises)

A tuple is like a list that cannot be changed. We say it is **immutable**. Use a tuple for values that belong together and should stay the same, such as the days of the week.

## Creating a Tuple

Use round brackets:

```py
fruits = ('banana', 'orange', 'mango', 'lemon')
empty = ()

print(fruits)       # ('banana', 'orange', 'mango', 'lemon')
print(len(fruits))  # 4
print(len(empty))   # 0
```

## Getting Items

Indexing, slicing and `in` work exactly as they do for lists:

```py
print(fruits[0])          # banana
print(fruits[-1])         # lemon
print(fruits[1:3])        # ('orange', 'mango')
print('mango' in fruits)  # True
```

A slice of a tuple is a new tuple.

## Unpacking a Tuple

```py
location = ('Kampala', 'Uganda')
city, country = location

print(city)     # Kampala
print(country)  # Uganda
```

As with lists, a name with `*` collects the items that are left:

```py
first, *others = fruits
print(first)   # banana
print(others)  # ['orange', 'mango', 'lemon']
```

The collected items are always in a list.

**Try it:** unpack `('Soap', 3500, 20)` into the name, price and quantity of a product. Print the value of the stock. (70000)

## Counting and Finding Items

Tuples have only two methods, because they cannot be changed:

```py
marks = (70, 85, 70, 90)

print(marks.count(70))  # 2
print(marks.index(85))  # 1
```

## Joining Tuples

`+` creates a new tuple:

```py
vegetables = ('tomato', 'onion')
food = fruits + vegetables

print(food)  # ('banana', 'orange', 'mango', 'lemon', 'tomato', 'onion')
```

## Changing a Tuple

We cannot add, change or remove items. If we need a different version, we convert the tuple to a list, change the list, and convert it back:

```py
fruit_list = list(fruits)
fruit_list[0] = 'apple'
fruits = tuple(fruit_list)

print(fruits)  # ('apple', 'orange', 'mango', 'lemon')
```

If you need to do this often, use a list from the start.

We cannot delete one item, but `del fruits` deletes the whole variable.

**Try it:** store a date of birth as `(2008, 5, 14)`. Try to change the year to 2009 and read the error. Then make the change by using a list. (`(2009, 5, 14)`)

## Common Mistakes

**1. Trying to change an item:**

```py
# fruits[0] = 'banana'  # TypeError: 'tuple' object does not support item assignment
```

**2. Forgetting the comma in a tuple with one item.** The comma makes the tuple, not the brackets:

```py
print(type(('mango')))   # <class 'str'>
print(type(('mango',)))  # <class 'tuple'>
```

**3. Unpacking into the wrong number of names.** Two names need exactly two items, unless one of the names has `*`.

## Summary

| Task | Code |
| --- | --- |
| Create | `fruits = ('banana', 'mango')` |
| Create with one item | `fruits = ('banana',)` |
| Get an item | `fruits[0]` |
| Unpack | `city, country = location` |
| Count and find | `marks.count(70)`, `marks.index(70)` |
| Join | `tuple_one + tuple_two` |
| Convert | `list(fruits)`, `tuple(fruit_list)` |

## When to Use a List or a Tuple

| Use a list when | Use a tuple when |
| --- | --- |
| items will be added, removed or changed | the values should never change |
| for example, a shopping list | for example, a date of birth |

## Exercises

### Level 1

1. Create an empty tuple
2. Create a tuple containing names of your sisters and your brothers (imaginary siblings are fine)
3. Join brothers and sisters tuples and assign it to siblings
4. How many siblings do you have?
5. Modify the siblings tuple and add the name of your father and mother and assign it to family_members

### Level 2

1. Unpack siblings and parents from family_members
1. Create fruits, vegetables and animal products tuples. Join the three tuples and assign it to a variable called food_stuff_tp.
1. Change the about food_stuff_tp  tuple to a food_stuff_lt list
1. Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list.
1. Slice out the first three items and the last three items from food_stuff_lt list
1. Delete the food_stuff_tp tuple completely
1. Check if an item exists in  tuple:

- Check if 'Estonia' is a nordic country
- Check if 'Iceland' is a nordic country

  ```py
  nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
  ```

### Real-Life Practice

1. A map stores Kampala as `(0.3476, 32.5825)`. Unpack the latitude and longitude, and print them in a clear sentence.
2. A learner's marks are `(65, 72, 58, 72, 80)`. Find the highest mark, the number of times 72 appears, and the average. (80, 2, 69.4)
3. Would you use a list or a tuple for each of these? Give a reason: the days of the week, a shopping basket, a person's date of birth, today's sales. (tuple, list, tuple, list)

[<< Day 5](../05_Day_Lists/05_lists.md) | [Day 7 >>](../07_Day_Sets/07_sets.md)
