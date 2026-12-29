# Day 24 - Statistics and NumPy

[<< Day 23](../23_Day_Virtual_environment/23_virtual_environment.md) | [Day 25 >>](../25_Day_Pandas/25_pandas.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- describe a set of numbers with the mean, median, mode and standard deviation
- create NumPy arrays and calculate with whole arrays at once
- pick rows, columns and values from a table of numbers
- draw a line graph and a histogram

**In this lesson:**

- [Statistics and Data](#statistics-and-data)
- [The statistics Module](#the-statistics-module)
- [Installing and Importing NumPy](#installing-and-importing-numpy)
- [Creating Arrays](#creating-arrays)
- [Calculating with Arrays](#calculating-with-arrays)
- [Getting Items](#getting-items)
- [Filtering](#filtering)
- [Changing Values and Missing Values](#changing-values-and-missing-values)
- [Creating Arrays Quickly](#creating-arrays-quickly)
- [Changing the Shape](#changing-the-shape)
- [Statistics with NumPy](#statistics-with-numpy)
- [Random Numbers](#random-numbers)
- [Drawing Graphs](#drawing-graphs)
- [Working with Matrices](#working-with-matrices)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

## Statistics and Data

**Data** is information that we collect, such as marks, prices or rainfall. **Statistics** is the work of collecting, organising, showing and explaining data.

A shop owner who asks "Which day do I sell most?" is asking a statistics question. Python can answer it in seconds, even for thousands of sales.

| Word | Meaning | For 20, 20, 24, 25, 26 |
| --- | --- | --- |
| mean | the total divided by how many values there are | 23 |
| median | the middle value when they are in order | 24 |
| mode | the value that appears most often | 20 |
| range | the largest value minus the smallest | 6 |
| standard deviation | how far the values usually are from the mean | about 2.5 |

A small standard deviation means that the values are close together. A large one means that they are spread out.

## The statistics Module

The `statistics` module comes with Python. It is enough for a short list:

```py
import statistics

marks = [55, 72, 60, 72, 91]

print(statistics.mean(marks))    # 70
print(statistics.median(marks))  # 72
print(statistics.mode(marks))    # 72
print(round(statistics.pstdev(marks), 2))  # 12.44
```

`pstdev()` is the standard deviation of a whole group. If your data is only a sample of a bigger group, use `stdev()`.

**Try it:** a trader sold 12, 15, 11, 30 and 12 kg of beans in five days. Find the mean and the median. Which one describes a normal day better, and why? (16, 12. The median, because one unusual day of 30 kg raises the mean.)

## Installing and Importing NumPy

**NumPy** works with large groups of numbers quickly. We also install **Matplotlib**, which draws graphs. Create and activate a virtual environment as on [Day 23](../23_Day_Virtual_environment/23_virtual_environment.md), then type:

```sh
python -m pip install numpy matplotlib
```

Programmers import NumPy with the short name `np`:

```py
import numpy as np
```

> You can write these examples in a `.py` file. Many people who work with data use a **Jupyter notebook**, which shows each result under its code. To use one in VS Code, create a file whose name ends in `.ipynb`.

## Creating Arrays

An **array** is NumPy's kind of list. We can make one from a list or a tuple:

```py
prices = np.array([2000, 3500, 5000])

print(prices)        # [2000 3500 5000]
print(type(prices))  # <class 'numpy.ndarray'>
print(prices.tolist())  # [2000, 3500, 5000]
```

NumPy prints arrays without commas. `tolist()` changes an array back into a list.

A list of lists becomes a table, called a **two-dimensional array**. Here each row is a learner and each column is a subject:

```py
# columns: Maths, English, Biology
marks = np.array([
    [72, 65, 80],  # Amina
    [55, 70, 62],  # Moses
    [90, 84, 88],  # Sarah
])

print(marks)
```

```text
[[72 65 80]
 [55 70 62]
 [90 84 88]]
```

### Shape, Size and Data Type

```py
print(marks.shape)  # (3, 3)
print(marks.size)   # 9
print(prices.shape) # (3,)
print(marks.dtype)  # int64
```

- `shape` gives the number of rows, then columns.
- `size` gives the number of values.
- `dtype` gives the type of the values. All the values in an array have the same type. `int64` is a whole number and `float64` is a decimal number.

Use `astype()` to change the type:

```py
print(prices.astype(float))              # [2000. 3500. 5000.]
print(np.array([2.9, 3.1]).astype(int))  # [2 3]
print(np.array([1, 0, 1]).astype(bool))  # [ True False  True]
```

Changing to `int` cuts off the decimal part. It does not round.

**Try it:** create an array with 2 rows and 4 columns for the number of customers in two shops from Monday to Thursday. Check its shape and size. ((2, 4), 8)

## Calculating with Arrays

To add 500 to every price in a list, you need a loop. With an array, one line is enough:

```py
print(prices + 500)     # [2500 4000 5500]
print(prices * 2)       # [ 4000  7000 10000]
print(prices / 1000)    # [2.  3.5 5. ]
print(prices * 90 // 100)  # [1800 3150 4500]
```

The other operators, `-`, `%` and `**`, work in the same way.

Two arrays of the same shape are matched value by value:

```py
quantities = np.array([10, 4, 6])

print(prices * quantities)        # [20000 14000 30000]
print((prices * quantities).sum())  # 64000
```

**Try it:** three workers earn 15000, 20000 and 18000 shillings a day, and worked 5, 6 and 4 days. Find the pay of each worker and the total. (`[75000 120000 72000]`, 267000)

## Getting Items

One-dimensional arrays use indexes and slices like lists. For a table, write `[row, column]`, and count from 0:

```py
print(marks[0])     # [72 65 80]
print(marks[0, 2])  # 80
print(marks[:, 0])  # [72 55 90]
```

`marks[0]` is Amina's row. `marks[0, 2]` is Amina's Biology mark. A colon means "all", so `marks[:, 0]` is the Maths mark of every learner.

Slices take part of a table. This gives the first two learners and the first two subjects:

```py
print(marks[0:2, 0:2])
```

```text
[[72 65]
 [55 70]]
```

A step of `-1` reverses the order, as it does in lists. `marks[::-1]` reverses the rows, and `marks[::-1, ::-1]` reverses the rows and the columns.

## Filtering

A comparison checks every value and gives `True` or `False` for each. Put it in square brackets to keep only the values that are `True`:

```py
maths = marks[:, 0]

print(maths >= 60)         # [ True False  True]
print(maths[maths >= 60])  # [72 90]
print((marks >= 80).sum()) # 4
```

`sum()` counts `True` as 1, so the last line shows how many marks are 80 or more.

**Try it:** the rainfall in one week, in millimetres, was `[0, 12, 5, 0, 20, 3, 0]`. Print the days with more than 4 mm, and count the days with no rain. (`[12 5 20]`, 3)

## Changing Values and Missing Values

Change a value by its position:

```py
marks[1, 0] = 58  # Moses's Maths mark was corrected
print(marks[1])   # [58 70 62]
```

Sometimes a value is unknown, such as the mark of a learner who was sick. Do not write 0, because 0 is a real mark. Use `np.nan`, which means "not a number":

```py
english = np.array([65, np.nan, 84])

print(np.mean(english))     # nan
print(np.nanmean(english))  # 74.5
```

A normal calculation with `nan` gives `nan`. `nanmean()` leaves the missing values out. There are also `nansum()`, `nanmin()` and `nanmax()`.

## Creating Arrays Quickly

```py
print(np.zeros(3))              # [0. 0. 0.]
print(np.ones(3, dtype=int))    # [1 1 1]
print(np.arange(0, 11, 2))      # [ 0  2  4  6  8 10]
print(np.linspace(0, 1, 5))     # [0.   0.25 0.5  0.75 1.  ]
print(np.tile([1, 2], 3))       # [1 2 1 2 1 2]
print(np.repeat([1, 2], 3))     # [1 1 1 2 2 2]
```

- `arange(start, stop, step)` works like `range()`, so the stop value is not included.
- `linspace(start, stop, how_many)` gives evenly spaced values and **includes** the stop value.
- `tile()` repeats the whole list, and `repeat()` repeats each value.

`np.zeros((2, 3))` gives a table with 2 rows and 3 columns. For values such as 10, 100 and 1000, use `np.logspace(1, 3, 3)`, which gives powers of 10.

## Changing the Shape

`reshape()` arranges the same values in a new number of rows and columns. The total number of values must stay the same:

```py
sales = np.array([45, 52, 38, 60, 75, 90])  # two weeks, three days each
weeks = sales.reshape(2, 3)

print(weeks)
print(weeks.flatten())
```

```text
[[45 52 38]
 [60 75 90]]
[45 52 38 60 75 90]
```

`flatten()` changes a table back into one row.

Join arrays with `hstack()` (side by side) or `vstack()` (one above the other):

```py
morning = np.array([10, 12, 9])
evening = np.array([20, 25, 18])

print(np.hstack((morning, evening)))
print(np.vstack((morning, evening)))
```

```text
[10 12  9 20 25 18]
[[10 12  9]
 [20 25 18]]
```

## Statistics with NumPy

```py
print(marks.min())     # 58
print(marks.max())     # 90
print(round(marks.mean(), 1))  # 74.3
print(np.median(marks))        # 72.0
print(round(marks.std(), 1))   # 11.0
print(np.percentile(marks, 25))  # 65.0
```

`np.percentile(marks, 25)` is the value below which about 25 percent of the marks fall.

### Rows or Columns

Usually we want one answer for each learner or each subject. Choose the direction with `axis`:

```py
print(marks.mean(axis=1).round(1))  # [72.3 63.3 87.3]
print(marks.mean(axis=0).round(1))  # [73.3 73.  76.7]
print(marks.max(axis=0))            # [90 84 88]
```

| Code | Direction | In this table |
| --- | --- | --- |
| `axis=1` | across each row | one answer for each learner |
| `axis=0` | down each column | one answer for each subject |

**Try it:** use your table of customers in two shops. Find the total for each shop and the average for each day.

## Random Numbers

Random numbers are useful for games, for choosing a sample, and for practice data. The results change each time:

```py
rng = np.random.default_rng()

print(rng.integers(1, 7, size=5))   # e.g. [3 6 1 1 4]
print(rng.random(2))                # e.g. [0.5312 0.0894]
print(rng.choice(['red', 'blue'], size=3))  # e.g. ['blue' 'red' 'blue']
```

`integers(1, 7)` gives whole numbers from 1 to 6, because the stop value is not included.

To get the same numbers every time, give a starting number, called a **seed**: `np.random.default_rng(1)`.

In many large groups, such as people's heights, most values are near the mean and few are far from it. This is called a **normal distribution**. `rng.normal(60, 10, 1000)` makes 1000 values with a mean near 60 and a standard deviation near 10.

## Drawing Graphs

A graph shows a pattern faster than a table of numbers.

### Line Graph

A rider charges 1000 shillings to start and 500 shillings for each kilometre:

```python
import matplotlib.pyplot as plt

distance = np.arange(0, 11)
fare = 1000 + 500 * distance

plt.plot(distance, fare)
plt.title('Fare for a journey')
plt.xlabel('Distance (km)')
plt.ylabel('Fare (UGX)')
plt.grid()
plt.show()
```

![A straight line that rises from 1,000 shillings at 0 km to 6,000 shillings at 10 km](../images/day24_fare_line.png)

The line is straight because every kilometre adds the same amount. This is a **linear** relationship.

### Histogram

A histogram groups values and shows how many are in each group:

```python
rng = np.random.default_rng(1)
exam_marks = rng.normal(60, 10, 1000)

plt.hist(exam_marks, bins=20, edgecolor='white')
plt.title('Marks of 1,000 learners')
plt.xlabel('Mark')
plt.ylabel('Number of learners')
plt.show()
```

![A histogram shaped like a hill, highest near a mark of 60](../images/day24_marks_histogram.png)

Most marks are near 60. Always give a graph a title, and label both axes with their units.

**Try it:** draw a line graph of a week's rainfall: `[0, 12, 5, 0, 20, 3, 0]`. Label both axes.

## Working with Matrices

This section is for learners who have met matrices in mathematics. In NumPy, a matrix is a two-dimensional array.

The **dot product** multiplies matching values and adds the results. It gives a shopping bill in one step:

```py
print(np.dot(prices, quantities))  # 64000
```

Use `@` to multiply matrices, and `np.linalg.solve()` to solve simultaneous equations. Suppose 2 chapatis and 1 tea cost 3500 shillings, and 1 chapati and 3 teas cost 5500:

```py
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print((a @ b).tolist())            # [[19, 22], [43, 50]]
print(round(np.linalg.det(b), 1))  # -2.0

amounts = np.array([[2, 1], [1, 3]])
costs = np.array([3500, 5500])
print(np.linalg.solve(amounts, costs))  # [1000. 1500.]
```

A chapati costs 1000 shillings and a tea costs 1500. `a * b` is different: it only multiplies the values in matching positions.

## Common Mistakes

**1. Forgetting the square brackets.** `np.array(1, 2, 3)` gives a `TypeError`. Write `np.array([1, 2, 3])`.

**2. Expecting a list to calculate like an array.**

```py
print([2000, 3500] * 2)            # [2000, 3500, 2000, 3500]
print(np.array([2000, 3500]) * 2)  # [4000 7000]
```

**3. Changing a slice by accident.** A slice of an array is not a copy, so changing it also changes the original. Use `copy()`:

```py
original = np.array([10, 20, 30])
part = original[:2]
part[0] = 99
print(original)  # [99 20 30]

safe = original[:2].copy()
safe[0] = 5
print(original)  # [99 20 30]
```

**4. Mixing up `axis=0` and `axis=1`.** Count the answers. If you want one answer for each row, use `axis=1`.

## Summary

| Task | Code |
| --- | --- |
| Create an array | `np.array([1, 2, 3])` |
| Rows and columns | `a.shape` |
| Calculate with every value | `a * 2` |
| One value, one row, one column | `a[0, 2]`, `a[0]`, `a[:, 0]` |
| Filter | `a[a > 50]` |
| Average | `a.mean()`, `a.mean(axis=0)` |
| Ignore missing values | `np.nanmean(a)` |
| Change the shape | `a.reshape(2, 3)` |
| Random whole numbers | `np.random.default_rng().integers(1, 7)` |

### Lists and Arrays

| List | NumPy array |
| --- | --- |
| can mix different types | all values have one type |
| can grow and shrink | keeps its size; joining makes a new array |
| needs a loop to calculate | calculates with every value at once |
| good for general work | faster and uses less memory for many numbers |

## Exercises

### Level 1

1. Repeat all the examples in this lesson.
2. Create an array of the whole numbers from 1 to 20. From it, make an array of the even numbers. Find their sum. (110)
3. Change the temperatures `[25, 30, 18, 22]` from °C to °F with one line of code. Multiply by 9, divide by 5, and add 32. (`[77. 86. 64.4 71.6]`)
4. Create a table with 3 rows and 4 columns from the numbers 1 to 12. Print its second row, its last column, and the number in row 3, column 2. (`[5 6 7 8]`, `[ 4  8 12]`, 10)

### Level 2

1. The marks of three learners in four tests are `[[60, 72, 55, 80], [45, 50, 62, 58], [90, 85, 88, 95]]`. Find each learner's average (66.75, 53.75, 89.5), each test's average to 1 decimal place (65.0, 69.0, 68.3, 77.7), and the number of marks below 60 (4).
2. Roll two dice 1000 times with random numbers. Add each pair, and draw a histogram of the totals. Which total appears most often? Explain why.
3. Create an 8 by 8 table of zeros. Use slices with a step of 2 to change it into a chessboard of 0s and 1s. How many 1s are there? (32)

### Level 3

1. The file `data/weight-height.csv` has the heights, in inches, and the weights, in pounds, of 10,000 people. Read the numbers with this code, then answer the questions:

    ```python
    people = np.loadtxt('./data/weight-height.csv', delimiter=',', skiprows=1, usecols=(1, 2))
    heights = people[:, 0] * 2.54      # centimetres
    weights = people[:, 1] * 0.453592  # kilograms
    ```

   1. Find the mean and the standard deviation of the heights. (168.6 cm, 9.8 cm)
   2. Find the median weight. (73.1 kg)
   3. How many people are taller than 180 cm? (1341)
   4. Draw a histogram of the heights. Where is the highest part, and what does that tell you?

### Real-Life Practice

1. A shop's sales in thousands of shillings, for three weeks from Monday to Saturday, are:

    ```py
    sales = np.array([
        [45, 52, 38, 60, 75, 90],
        [50, 48, 41, 66, 80, 95],
        [40, 55, 36, 58, 70, 88],
    ])
    ```

    Find the total for each week, the average for each day to 1 decimal place, and the best day of the week. (`[360 380 347]`, `[45. 51.7 38.3 61.3 75. 91.]`, Saturday)

2. A farmer harvests 120, 95 and 140 kg of coffee from three gardens. Their sizes are 2, 1.5 and 2.5 acres. Which garden gives the most coffee for each acre? (the second, with 63.3 kg)
3. The number of patients at a clinic on seven days was 34, 41, unknown, 38, 52, 47 and 29. Store the unknown value correctly, then find the mean of the other days. (40.17)

[<< Day 23](../23_Day_Virtual_environment/23_virtual_environment.md) | [Day 25 >>](../25_Day_Pandas/25_pandas.md)
