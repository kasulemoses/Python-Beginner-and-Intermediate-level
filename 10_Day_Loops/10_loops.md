# Day 10 - Loops

[<< Day 9](../09_Day_Conditionals/09_conditionals.md) | [Day 11 >>](../11_Day_Functions/11_functions.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- repeat an action for every item in a collection
- repeat an action while a condition is true
- build a total or a count with a loop
- stop a loop early or skip an item

**In this lesson:**

- [For Loop](#for-loop)
- [Looping through a Dictionary](#looping-through-a-dictionary)
- [Range](#range)
- [Enumerate and Zip](#enumerate-and-zip)
- [Building a Result with a Loop](#building-a-result-with-a-loop)
- [While Loop](#while-loop)
- [Break and Continue](#break-and-continue)
- [Nested Loops](#nested-loops)
- [Else and Pass](#else-and-pass)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

A loop repeats code, so we do not have to write the same lines many times. Python has two kinds:

- A `for` loop goes through items one at a time. Use it when you know what to go through.
- A `while` loop repeats as long as a condition is `True`. Use it when you do not know how many times to repeat.

## For Loop

```py
fruits = ['banana', 'orange', 'mango']

for fruit in fruits:
    print(fruit)
```

```text
banana
orange
mango
```

Each time round, `fruit` holds the next item. You choose this name.

The same loop works with any collection: a list, tuple, set or string.

```py
for letter in 'Hi!':
    print(letter)
```

```text
H
i
!
```

**Try it:** print a greeting, such as `Welcome, Amina`, for each of three friends in a list.

## Looping through a Dictionary

A plain loop gives the keys. Use `items()` to get the keys and values together:

```py
marks = {'Maths': 80, 'English': 75}

for subject in marks:
    print(subject)

for subject, mark in marks.items():
    print(f'{subject}: {mark}')
```

```text
Maths
English
Maths: 80
English: 75
```

## Range

`range()` produces numbers to loop through. Like a slice, it does not include the stop number:

```py
for number in range(3):
    print(number)
```

```text
0
1
2
```

We can also give a start and a step. `list()` lets us see all the numbers:

```py
print(list(range(5)))         # [0, 1, 2, 3, 4]
print(list(range(1, 6)))      # [1, 2, 3, 4, 5]
print(list(range(0, 11, 2)))  # [0, 2, 4, 6, 8, 10]
print(list(range(5, 0, -1)))  # [5, 4, 3, 2, 1]
```

**Try it:** print the 7 times table from 1 to 12. The last line should be `7 x 12 = 84`.

## Enumerate and Zip

Use `enumerate()` when you need the index as well as the item:

```py
for index, fruit in enumerate(['banana', 'orange']):
    print(index, fruit)
```

```text
0 banana
1 orange
```

To count from 1, write `enumerate(items, start=1)`.

Use `zip()` to go through two lists together:

```py
names = ['Amina', 'Moses']
scores = [80, 75]

for name, score in zip(names, scores):
    print(f'{name} scored {score}')
```

```text
Amina scored 80
Moses scored 75
```

`zip()` stops when the shorter list ends.

## Building a Result with a Loop

Create a variable before the loop, then update it each time round:

```py
sales = [12000, 8500, 30000]
total = 0

for sale in sales:
    total += sale

print(total)  # 50500
```

`print(total)` is not indented, so it runs once, after the loop has finished.

**Try it:** a rider's fares are `[2000, 3000, 5000, 2000]`. Use a loop to find the total, and to count the fares above 2500. (12000, 2)

## While Loop

```py
count = 0

while count < 3:
    print(count)
    count += 1
```

```text
0
1
2
```

The condition is checked before each repeat. `count += 1` is important: without it, `count` would stay at 0 and the loop would never end.

**Try it:** you save 15000 shillings every week. Use a `while` loop to find how many weeks it takes to reach at least 100000. (7)

## Break and Continue

`break` stops the loop completely. `continue` skips to the next repeat. Both work in `for` and `while` loops:

```py
for number in range(1, 6):
    if number == 3:
        break
    print('break:', number)

for number in range(1, 6):
    if number == 3:
        continue
    print('continue:', number)
```

```text
break: 1
break: 2
continue: 1
continue: 2
continue: 4
continue: 5
```

**Try it:** search for `'sugar'` in `['soap', 'sugar', 'rice']`. Print its index and stop as soon as you find it. (1)

## Nested Loops

A loop can go inside another loop. The inner loop runs completely for each repeat of the outer loop:

```py
for row in range(1, 3):
    for seat in range(1, 4):
        print(f'row {row}, seat {seat}')
```

```text
row 1, seat 1
row 1, seat 2
row 1, seat 3
row 2, seat 1
row 2, seat 2
row 2, seat 3
```

`print()` normally ends with a new line. Use `end` to stay on the same line:

```py
for number in range(1, 4):
    print(number, end=' ')
print()
```

```text
1 2 3 
```

## Else and Pass

An `else` after a loop runs only if the loop finished without `break`. It is useful when searching:

```py
for fruit in ['banana', 'orange']:
    if fruit == 'mango':
        print('Found it')
        break
else:
    print('No mango')
```

```text
No mango
```

`pass` does nothing. Use it where Python needs a line of code but you have not written it yet:

```py
for number in range(3):
    pass
```

## Common Mistakes

**1. Writing a `while` loop that never ends.** Make sure something inside the loop changes the condition. If a program gets stuck, press `Ctrl + C`.

**2. Forgetting that `range()` stops early.** To count from 1 to 10, write `range(1, 11)`.

**3. Changing a list while looping through it.** Items get skipped. Loop through a copy instead:

```py
numbers = [1, 2, 2, 3]

for number in numbers.copy():
    if number == 2:
        numbers.remove(number)

print(numbers)  # [1, 3]
```

## Summary

| Task | Code |
| --- | --- |
| Go through items | `for item in items:` |
| Repeat 10 times | `for number in range(10):` |
| Go through a dictionary | `for key, value in data.items():` |
| Get the index and the item | `for index, item in enumerate(items):` |
| Go through two lists | `for a, b in zip(list_a, list_b):` |
| Repeat while true | `while condition:` |
| Stop the loop | `break` |
| Skip to the next repeat | `continue` |

## Exercises

### Level 1

1. Iterate 0 to 10 using for loop, do the same using while loop.
2. Iterate 10 to 0 using for loop, do the same using while loop.
3. Write a loop that makes seven calls to print(), so we get on the output the following triangle:

   ```py
     #
     ##
     ###
     ####
     #####
     ######
     #######
   ```

4. Use nested loops to create the following:

   ```sh
   # # # # # # # #
   # # # # # # # #
   # # # # # # # #
   # # # # # # # #
   # # # # # # # #
   # # # # # # # #
   # # # # # # # #
   # # # # # # # #
   ```

5. Print the following pattern:

   ```sh
   0 x 0 = 0
   1 x 1 = 1
   2 x 2 = 4
   3 x 3 = 9
   4 x 4 = 16
   5 x 5 = 25
   6 x 6 = 36
   7 x 7 = 49
   8 x 8 = 64
   9 x 9 = 81
   10 x 10 = 100
   ```

6. Iterate through the list, ['Python', 'Numpy','Pandas','Django', 'Flask'] using a for loop and print out the items.
7. Use for loop to iterate from 0 to 100 and print only even numbers
8. Use for loop to iterate from 0 to 100 and print only odd numbers

### Level 2

1.  Use for loop to iterate from 0 to 100 and print the sum of all numbers.

```sh
The sum of all numbers is 5050.
```

2. Use for loop to iterate from 0 to 100 and print the sum of all evens and the sum of all odds.

   ```sh
   The sum of all evens is 2550. And the sum of all odds is 2500.
   ```

### Level 3

1. Go to the data folder and use the [countries.py](../data/countries.py) file. Loop through the countries and extract all the countries containing the word _land_.
1. This is a fruit list, ['banana', 'orange', 'mango', 'lemon'] reverse the order using loop.
1. Go to the data folder and use the [countries_data.py](../data/countries-data.py) file.
   1. What are the total number of languages in the data
   2. Find the ten most spoken languages from the data
   3. Find the 10 most populated countries in the world

### Real-Life Practice

1. Print a receipt from `{'bread': 5000, 'milk': 2000, 'eggs': 15000}`, with one item on each line and the total at the end. (22000)
2. Write a program that gives a user three chances to type the PIN `4321`. Stop when it is correct. After three wrong attempts, print `Account locked`.
3. A town has 5000 people and grows by 3 percent every year. After how many years does it have more than 6000 people? (7)

[<< Day 9](../09_Day_Conditionals/09_conditionals.md) | [Day 11 >>](../11_Day_Functions/11_functions.md)
