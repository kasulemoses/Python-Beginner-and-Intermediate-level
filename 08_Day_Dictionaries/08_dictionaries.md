# Day 8 - Dictionaries

[<< Day 7](../07_Day_Sets/07_sets.md) | [Day 9 >>](../09_Day_Conditionals/09_conditionals.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

- [What is a Dictionary?](#what-is-a-dictionary)
- [Creating a Dictionary](#creating-a-dictionary)
- [Getting Values](#getting-values)
- [Adding and Changing Items](#adding-and-changing-items)
- [Checking for a Key](#checking-for-a-key)
- [Removing Items](#removing-items)
- [Getting Keys, Values and Items](#getting-keys-values-and-items)
- [Copying a Dictionary](#copying-a-dictionary)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

## What is a Dictionary?

A list finds a value by its position. A dictionary finds a value by its **key**, like looking up a name in a phone book to get the number.

A dictionary stores `key: value` pairs. It is mutable, so we can change it after creating it. Each key appears only once, and items stay in the order we added them.

The examples below build on each other, so type them in the same file, in order.

## Creating a Dictionary

Use curly brackets, with a colon between each key and its value:

```py
person = {
    'first_name': 'Amina',
    'age': 25,
    'country': 'Uganda',
    'is_married': True,
    'skills': ['HTML', 'Python'],
    'address': {'city': 'Kampala', 'street': 'Market Street'}
}

print(len(person))  # 6
```

A value can be any data type, including a list or another dictionary. `len()` counts the pairs.

To start with an empty dictionary, use `{}`.

## Getting Values

Put the key in square brackets:

```py
print(person['first_name'])       # Amina
print(person['skills'][0])        # HTML
print(person['address']['city'])  # Kampala
```

If the key does not exist, square brackets raise a `KeyError`. Use `get()` when a key might be missing:

```py
print(person.get('country'))           # Uganda
print(person.get('phone'))             # None
print(person.get('phone', 'Unknown'))  # Unknown
```

## Adding and Changing Items

Both use the same code. If the key is new, the item is added. If the key already exists, its value is replaced:

```py
person['job'] = 'Teacher'  # new key: adds an item
person['age'] = 26         # existing key: changes the value

print(person['job'])  # Teacher
print(person['age'])  # 26
```

If a value is a list, we can use list methods on it:

```py
person['skills'].append('SQL')
print(person['skills'])  # ['HTML', 'Python', 'SQL']
```

## Checking for a Key

The `in` operator checks the keys, not the values:

```py
print('country' in person)  # True
print('Uganda' in person)   # False
```

## Removing Items

```py
job = person.pop('job')    # removes the item and returns its value
print(job)                 # Teacher

del person['is_married']   # removes the item
print(len(person))         # 5

last_item = person.popitem()  # removes and returns the last item
print(last_item[0])           # address
```

To remove every item, use `clear()`:

```py
scores = {'Maths': 80, 'English': 75}
scores.clear()
print(scores)  # {}
```

## Getting Keys, Values and Items

```py
marks = {'Maths': 80, 'English': 75}

print(list(marks.keys()))    # ['Maths', 'English']
print(list(marks.values()))  # [80, 75]
print(list(marks.items()))   # [('Maths', 80), ('English', 75)]
```

`items()` gives each pair as a tuple. We use `list()` because these methods return special view objects, not lists. You will use all three with loops on Day 10.

## Copying a Dictionary

Using `=` does not make a copy. It gives the same dictionary a second name. Use `copy()`:

```py
same_marks = marks
marks_copy = marks.copy()

marks['Maths'] = 90

print(same_marks['Maths'])  # 90
print(marks_copy['Maths'])  # 80
```

`copy()` copies only the outer dictionary. A list or dictionary stored inside it is still shared.

## Common Mistakes

**1. Using square brackets for a key that may not exist**

```py
# print(person['phone'])   # KeyError: 'phone'
print(person.get('phone'))  # None
```

**2. Writing the same key twice.** Python keeps only the last value and gives no error:

```py
pupil = {'name': 'Moses', 'name': 'Sarah'}
print(pupil)  # {'name': 'Sarah'}
```

**3. Printing the result of `clear()`.** It empties the dictionary but returns `None`. Call it first, then print the dictionary.

## Summary

| Task | Code |
| --- | --- |
| Get a value | `person['age']` |
| Get a value safely | `person.get('age')` |
| Add or change an item | `person['age'] = 26` |
| Check for a key | `'age' in person` |
| Remove an item | `person.pop('age')` or `del person['age']` |
| Remove all items | `person.clear()` |
| Count the items | `len(person)` |
| Copy | `person.copy()` |

## Exercises

1. Create an empty dictionary called dog
2. Add name, color, breed, legs, age to the dog dictionary
3. Create a student dictionary and add first_name, last_name, gender, age, marital status, skills, country, city and address as keys for the dictionary
4. Get the length of the student dictionary
5. Get the value of skills and check the data type, it should be a list
6. Modify the skills values by adding one or two skills
7. Get the dictionary keys as a list
8. Get the dictionary values as a list
9. Change the dictionary to a list of tuples using the `items()` method
10. Delete one of the items in the dictionary
11. Delete one of the dictionaries completely using `del`

[<< Day 7](../07_Day_Sets/07_sets.md) | [Day 9 >>](../09_Day_Conditionals/09_conditionals.md)
