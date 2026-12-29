# Day 9 - Conditionals

[<< Day 8](../08_Day_Dictionaries/08_dictionaries.md) | [Day 10 >>](../10_Day_Loops/10_loops.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- make a program choose between two or more actions
- combine conditions
- put conditions in the correct order
- find common mistakes in conditions

**In this lesson:**

- [If](#if)
- [If Else](#if-else)
- [If Elif Else](#if-elif-else)
- [Combining Conditions](#combining-conditions)
- [Nested Conditions](#nested-conditions)
- [Short Form](#short-form)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

Python normally runs every line from top to bottom. A conditional lets the program choose which lines to run.

## If

The indented code runs only when the condition is `True`:

```py
age = 20

if age >= 18:
    print('You can vote')  # You can vote
```

Notice the colon at the end of the `if` line and the four spaces before `print`. The spaces, called **indentation**, tell Python which lines belong to the `if`.

## If Else

`else` runs when the condition is `False`:

```py
age = 15

if age >= 18:
    print('You can vote')
else:
    print('You are too young to vote')
```

```text
You are too young to vote
```

**Try it:** a shop gives a 10 percent discount on a bill of 30000 shillings or more. Write a program that prints the amount to pay. Test it with 35000 and 20000. (31500.0, 20000)

## If Elif Else

Use `elif` when there are more than two choices. Python checks the conditions from top to bottom and runs **only the first one that is `True`**:

```py
temperature = 25

if temperature >= 30:
    print('Hot')
elif temperature >= 20:
    print('Warm')
else:
    print('Cool')
```

```text
Warm
```

You can use as many `elif` parts as you need. The `else` part is optional.

**Try it:** a rider charges 2000 shillings for up to 2 km, 3500 for up to 5 km, and 6000 for longer journeys. Print the fare for 4 km. (3500)

## Combining Conditions

Use the logical operators from Day 3. With `and`, both conditions must be `True`:

```py
age = 25
has_permit = True

if age >= 18 and has_permit:
    print('You can drive')
else:
    print('You cannot drive')
```

```text
You can drive
```

With `or`, one `True` condition is enough:

```py
user = 'James'
access_level = 5

if user == 'admin' or access_level >= 4:
    print('Access granted')
else:
    print('Access denied')
```

```text
Access granted
```

We can also check whether an item is in a list or a key is in a dictionary:

```py
fruits = ['banana', 'mango']

if 'mango' in fruits:
    print('We have mangoes')
```

```text
We have mangoes
```

**Try it:** a login is accepted only if the username is `'admin'` and the password is `'mango26'`. Test your program with a correct and an incorrect password.

## Nested Conditions

A conditional can go inside another one. Each level is indented further:

```py
paid_fees = True
has_id = False

if paid_fees:
    if has_id:
        print('Enter the exam room')
    else:
        print('Bring your ID card')
else:
    print('Pay the fees first')
```

```text
Bring your ID card
```

Nested code is harder to read. When you can, use `and` instead.

## Short Form

A simple `if`/`else` that chooses a value fits on one line:

```py
marks = 65
result = 'Pass' if marks >= 50 else 'Fail'

print(result)  # Pass
```

## Common Mistakes

**1. Using `=` instead of `==`.** `if age = 18:` is a `SyntaxError`. Compare with `==`.

**2. Putting the conditions in the wrong order.** Only the first `True` condition runs, so check the highest value first:

```py
marks = 95

if marks >= 50:
    print('Pass')
elif marks >= 90:
    print('Excellent')  # never runs
```

```text
Pass
```

**3. Writing an incomplete `or` condition.** Each side needs its own comparison:

```py
color = 'blue'

if color == 'red' or 'green':  # wrong: 'green' always counts as True
    print('Match')

if color == 'red' or color == 'green':  # correct
    print('This is not printed')
```

```text
Match
```

**4. Comparing `input()` with a number.** `input()` gives text, so write `int(input('Enter your age: '))`.

## Summary

| Task | Code |
| --- | --- |
| Run code if a condition is true | `if condition:` |
| Check another condition | `elif condition:` |
| Run code if nothing matched | `else:` |
| Need both conditions | `if a and b:` |
| Need at least one condition | `if a or b:` |
| Choose a value on one line | `x if condition else y` |

## Exercises

### Level 1

1. Get user input using input(“Enter your age: ”). If user is 18 or older, give feedback: You are old enough to drive. If below 18 give feedback to wait for the missing amount of years. Output:

    ```sh
    Enter your age: 30
    You are old enough to learn to drive.
    Output:
    Enter your age: 15
    You need 3 more years to learn to drive.
    ```

2. Compare the values of my_age and your_age using if … else. Who is older (me or you)? Use input(“Enter your age: ”) to get the age as input. You can use a nested condition to print 'year' for 1 year difference in age, 'years' for bigger differences, and a custom text if my_age = your_age. Output:

    ```sh
    Enter your age: 30
    You are 5 years older than me.
    ```

3. Get two numbers from the user using input prompt. If a is greater than b return a is greater than b, if a is less b return a is smaller than b, else a is equal to b. Output:

```sh
Enter number one: 4
Enter number two: 3
4 is greater than 3
```

### Level 2

   1. Write a code which gives grade to students according to theirs scores:

    ```sh
    90-100, A
    80-89, B
    70-79, C
    60-69, D
    0-59, F
    ```

   2. Get the month from user input then check if the season is Autumn, Winter, Spring or Summer. If the user input is:
    September, October or November, the season is Autumn.
    December, January or February, the season is Winter.
    March, April or May, the season is Spring
    June, July or August, the season is Summer
   3. The following list contains some fruits:

    ```sh
    fruits = ['banana', 'orange', 'mango', 'lemon']
    ```

    If a fruit doesn't exist in the list add the fruit to the list and print the modified list. If the fruit exists print('That fruit already exist in the list')

### Level 3

   1. Here we have a person dictionary. Feel free to modify it!

```py
        person={
    'first_name': 'Moses',
    'last_name': 'Okello',
    'age': 25,
    'country': 'Uganda',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
    }
```

     * Check if the person dictionary has skills key, if so print out the middle skill in the skills list.
     * Check if the person dictionary has skills key, if so check if the person has 'Python' skill and print out the result.
     * If a person skills has only JavaScript and React, print('He is a front end developer'), if the person skills has Node, Python, MongoDB, print('He is a backend developer'), if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), else print('unknown title') - for more accurate results more conditions can be nested!
     * If the person is married and if he lives in Uganda, print the information in the following format:

```py
    Moses Okello lives in Uganda. He is married.
```

### Real-Life Practice

1. A customer has 50000 shillings on a mobile money account. Withdrawing money costs 1000 shillings. Write a program that checks the PIN first, then checks that the balance covers the amount and the charge. Test a withdrawal of 49500 with the correct PIN. (not enough money)
2. A year is a leap year if it divides exactly by 4, but not by 100, unless it also divides exactly by 400. Write a program to check a year. Test 2024, 1900 and 2000. (leap, not leap, leap)
3. In an example tariff, the first 15 units of electricity cost 250 shillings each, and every unit after that costs 800 shillings. Find the cost of 10 units and of 40 units. (2500, 23750)

[<< Day 8](../08_Day_Dictionaries/08_dictionaries.md) | [Day 10 >>](../10_Day_Loops/10_loops.md)
