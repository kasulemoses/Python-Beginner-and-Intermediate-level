# Day 3 - Operators

[<< Day 2](../02_Day_Variables_builtin_functions/02_variables_builtin_functions.md) | [Day 4 >>](../04_Day_Strings/04_strings.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- calculate with Python and use the correct order of operations
- update a variable with operators such as `+=`
- compare values
- combine conditions with `and`, `or` and `not`

**In this lesson:**

- [Booleans](#booleans)
- [Arithmetic Operators](#arithmetic-operators)
- [Solving Problems with Operators](#solving-problems-with-operators)
- [Assignment Operators](#assignment-operators)
- [Comparison Operators](#comparison-operators)
- [Logical Operators](#logical-operators)
- [Checking with in and is](#checking-with-in-and-is)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

An operator is a symbol or word that works on values. In `3 + 2`, the operator is `+`.

## Booleans

A boolean is a value that is either `True` or `False`. The first letter must be a capital. You will get booleans whenever you compare values.

## Arithmetic Operators

| Operator | Meaning | Example | Result |
| --- | --- | --- | --- |
| `+` | Add | `7 + 2` | `9` |
| `-` | Subtract | `7 - 2` | `5` |
| `*` | Multiply | `7 * 2` | `14` |
| `/` | Divide | `7 / 2` | `3.5` |
| `//` | Divide and round down | `7 // 2` | `3` |
| `%` | Remainder (modulus) | `7 % 2` | `1` |
| `**` | Power | `7 ** 2` | `49` |

Division with `/` always gives a float, even when it divides exactly:

```py
print(6 / 2)   # 3.0
print(6 // 2)  # 3
```

The remainder operator is useful for checking whether a number divides exactly. An even number has remainder 0 when divided by 2:

```py
print(10 % 2)  # 0
print(11 % 2)  # 1
```

Python follows the usual order of operations. Use brackets to make the order clear:

```py
print(2 + 3 * 4)    # 14
print((2 + 3) * 4)  # 20
```

**Try it:** a farmer packs 130 eggs into trays of 30. Use `//` and `%` to find the number of full trays and the eggs left over. (4, 10)

## Solving Problems with Operators

Give each value a name, then calculate:

```py
# Area of a rectangle
length = 10
width = 20
area = length * width
print('Area:', area)  # Area: 200

# Area of a circle
radius = 10
area_of_circle = 3.14 * radius ** 2
print('Area of circle:', area_of_circle)  # Area of circle: 314.0

# Weight of an object
mass = 75
gravity = 9.81
weight = mass * gravity
print('Weight:', weight, 'N')  # Weight: 735.75 N
```

**Try it:** a room is 6 m long and 4.5 m wide. Find its area. One tile covers 0.25 m². How many tiles are needed? (27.0, 108.0)

## Assignment Operators

`=` stores a value. To update a variable using its current value, combine `=` with an arithmetic operator:

```py
score = 10
score += 5     # same as score = score + 5
print(score)   # 15

score -= 3     # same as score = score - 3
print(score)   # 12

score *= 2     # same as score = score * 2
print(score)   # 24
```

The same pattern works for `/=`, `//=`, `%=` and `**=`.

**Try it:** start with `airtime = 5000`. Use `-=` for a call that costs 1200 and `+=` for a top-up of 2000. Print the balance. (5800)

## Comparison Operators

A comparison always gives `True` or `False`:

| Operator | Meaning | Example | Result |
| --- | --- | --- | --- |
| `==` | Equal to | `3 == 2` | `False` |
| `!=` | Not equal to | `3 != 2` | `True` |
| `>` | Greater than | `3 > 2` | `True` |
| `<` | Less than | `3 < 2` | `False` |
| `>=` | Greater than or equal to | `3 >= 3` | `True` |
| `<=` | Less than or equal to | `3 <= 2` | `False` |

```py
print(len('mango') == len('avocado'))  # False
print(len('tomato') == len('potato'))  # True
```

## Logical Operators

Logical operators combine conditions:

- `and` is `True` only when both sides are `True`.
- `or` is `True` when at least one side is `True`.
- `not` turns `True` into `False`, and `False` into `True`.

```py
age = 20
has_ticket = False

print(age >= 18 and has_ticket)  # False
print(age >= 18 or has_ticket)   # True
print(not has_ticket)            # True
```

**Try it:** a person may drive if they are 18 or older **and** have a permit. Write the condition for a person who is 17 and has no permit. Predict the result before you run it. (False)

## Checking with in and is

`in` checks whether a value is inside another one:

```py
print('a' in 'Kampala')          # True
print('z' in 'Kampala')          # False
print('mango' not in ['banana']) # True
```

`is` checks whether two names refer to the same object, not whether their values are equal. For now, use it only with `None`, the value that means "nothing":

```py
result = None
print(result is None)  # True
```

## Common Mistakes

**1. Mixing up `=` and `==`.** `=` stores a value, and `==` compares two values.

**2. Using `is` to compare values.** Two lists can be equal and still be different objects:

```py
list_one = [1, 2, 3]
list_two = [1, 2, 3]

print(list_one == list_two)  # True
print(list_one is list_two)  # False
```

**3. Using `x` or `^`.** Multiply with `*` and find powers with `**`.

## Summary

| Task | Operators |
| --- | --- |
| Calculate | `+` `-` `*` `/` `//` `%` `**` |
| Store or update | `=` `+=` `-=` `*=` `/=` |
| Compare | `==` `!=` `>` `<` `>=` `<=` |
| Combine conditions | `and` `or` `not` |
| Check membership | `in` `not in` |
| Check for `None` | `is None` `is not None` |

## Exercises

1. Declare your age as integer variable
2. Declare your height as a float variable
3. Declare a variable that store a complex number
4. Write a script that prompts the user to enter base and height of the triangle and calculate an area of this triangle (area = 0.5 x b x h).

```py
    Enter base: 20
    Enter height: 10
    The area of the triangle is 100
```

5. Write a script that prompts the user to enter side a, side b, and side c of the triangle. Calculate the perimeter of the triangle (perimeter = a + b + c).

```py
Enter side a: 5
Enter side b: 4
Enter side c: 3
The perimeter of the triangle is 12
```

6. Get length and width of a rectangle using prompt. Calculate its area (area = length x width) and perimeter (perimeter = 2 x (length + width))
7. Get radius of a circle using prompt. Calculate the area (area = pi x r x r) and circumference (c = 2 x pi x r) where pi = 3.14.
8. Calculate the slope, x-intercept and y-intercept of y = 2x -2
9. Slope is (m = y2-y1/x2-x1). Find the slope and [Euclidean distance](https://en.wikipedia.org/wiki/Euclidean_distance#:~:text=In%20mathematics%2C%20the%20Euclidean%20distance,being%20called%20the%20Pythagorean%20distance.) between point (2, 2) and point (6,10) 
10. Compare the slopes in tasks 8 and 9.
11. Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0.
12. Find the length of 'python' and 'dragon' and make a falsy comparison statement.
13. Use _and_ operator to check if 'on' is found in both 'python' and 'dragon'
14. _I hope this course is not full of jargon_. Use _in_ operator to check if _jargon_ is in the sentence.
15. There is no 'on' in both dragon and python
16. Find the length of the text _python_ and convert the value to float and convert it to string
17. Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
18. Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.
19. Check if type of '10' is equal to type of 10
20. Check if int(float('9.8')) is equal to 10
21. Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?

```py
Enter hours: 40
Enter rate per hour: 28
Your weekly earning is 1120
```

22. Write a script that prompts the user to enter number of years. Calculate the number of seconds a person can live. Assume a person can live hundred years

```py
Enter number of years you have lived: 100
You have lived for 3153600000 seconds.
```

23. Write a Python script that displays the following table

```py
1 1 1 1 1
2 1 2 4 8
3 1 3 9 27
4 1 4 16 64
5 1 5 25 125
```

### Real-Life Practice

1. A boda-boda rider earns 85000 shillings in a day and spends 22000 on fuel and 10000 on food. Find the profit. The rider saves a quarter of it. How much is saved? (53000, 13250.0)
2. A video is 7384 seconds long. Use `//` and `%` to write this as hours, minutes and seconds. (2 hours, 3 minutes, 4 seconds)
3. A shop gives a discount if the bill is more than 50000 shillings or the customer is a member. Write the condition and test it for a member with a bill of 42000. (True)

[<< Day 2](../02_Day_Variables_builtin_functions/02_variables_builtin_functions.md) | [Day 4 >>](../04_Day_Strings/04_strings.md)
