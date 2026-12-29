# Day 25 - Pandas

[<< Day 24](../24_Day_Statistics/24_statistics.md) | [Day 26 >>](../26_Day_Python_web/26_python_web.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- store data in a table and read a table from a CSV file
- explore, select, filter and sort data
- add columns and correct wrong or missing values
- group data to answer real questions, then save the result

**In this lesson:**

- [What is Pandas?](#what-is-pandas)
- [Series](#series)
- [Creating a DataFrame](#creating-a-dataframe)
- [Reading a CSV File](#reading-a-csv-file)
- [Exploring the Data](#exploring-the-data)
- [Selecting Rows and Columns](#selecting-rows-and-columns)
- [Filtering](#filtering)
- [Adding and Changing Columns](#adding-and-changing-columns)
- [Correcting Data](#correcting-data)
- [Sorting and Grouping](#sorting-and-grouping)
- [Drawing a Graph](#drawing-a-graph)
- [Saving the Result](#saving-the-result)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

## What is Pandas?

**Pandas** works with tables, like a spreadsheet inside Python. A spreadsheet is fine for 50 rows. Pandas can handle many thousands, and it remembers every step, so you can repeat the work next month with new data.

It has two main types:

- A **DataFrame** is a table with rows and columns.
- A **Series** is one column of a table.

Install it in your virtual environment. We also need Matplotlib for the graph near the end:

```sh
python -m pip install pandas matplotlib
```

Programmers import pandas with the short name `pd`:

```py
import pandas as pd
```

## Series

```py
prices = pd.Series([5000, 3500, 5500])
print(prices)
```

```text
0    5000
1    3500
2    5500
dtype: int64
```

The numbers on the left are the **index**, which labels each row. The last line shows the type of the values.

We can choose our own labels, or make a Series from a dictionary, whose keys become the labels:

```py
prices = pd.Series({'Sugar': 5000, 'Soap': 3500, 'Rice': 5500})

print(prices['Soap'])  # 3500
print(prices.max())    # 5500
print(prices + 500)
```

```text
3500
5500
Sugar    5500
Soap     4000
Rice     6000
dtype: int64
```

`pd.Series([5000, 3500, 5500], index=['Sugar', 'Soap', 'Rice'])` gives the same Series. As with NumPy arrays, a calculation changes every value at once.

## Creating a DataFrame

The easiest way is a dictionary. Each key is a column name, and each list holds the values of that column:

```py
patients = pd.DataFrame({
    'Name': ['Amina', 'Moses', 'Sarah', 'John'],
    'District': ['Kampala', 'Jinja', 'Kampala', 'Gulu'],
    'Weight': [62, 78, 55, 70],
    'Height': [165, 175, 160, 172],
})

print(patients)
```

```text
    Name District  Weight  Height
0  Amina  Kampala      62     165
1  Moses    Jinja      78     175
2  Sarah  Kampala      55     160
3   John     Gulu      70     172
```

You can also build a table from a list of rows, or from a list of dictionaries. This is useful for data from JSON files and web scraping:

```py
rows = [['Amina', 'Kampala'], ['Moses', 'Jinja']]
table_1 = pd.DataFrame(rows, columns=['Name', 'District'])

records = [{'Name': 'Amina', 'District': 'Kampala'}, {'Name': 'Moses', 'District': 'Jinja'}]
table_2 = pd.DataFrame(records)

print(table_1.equals(table_2))  # True
```

**Try it:** create a DataFrame of five items in a shop, with the columns `Item`, `Price` and `Stock`.

## Reading a CSV File

The `data` folder of this course has a file named `shop_sales.csv`. It holds one week of sales from an invented shop. Run your program from the main course folder:

```py
sales = pd.read_csv('./data/shop_sales.csv')
print(sales.head())
```

```text
         date   item  quantity  unit_price
0  2026-03-02  Sugar       4.0        5000
1  2026-03-02   Soap       6.0        3500
2  2026-03-03   Rice       3.0        5500
3  2026-03-03  Sugar       2.0        5000
4  2026-03-04   Soap       5.0        3500
```

`head()` shows the first 5 rows, and `tail()` shows the last 5. For another number of rows, write it in the brackets, such as `head(3)`.

Did you notice that `quantity` has decimals? One quantity in the file is missing, and pandas uses decimal numbers for a column of whole numbers with a missing value.

## Exploring the Data

Always look at new data before you use it:

```py
print(sales.shape)          # (12, 4)
print(list(sales.columns))  # ['date', 'item', 'quantity', 'unit_price']
print(sales.isna().sum())
```

```text
(12, 4)
['date', 'item', 'quantity', 'unit_price']
date          0
item          0
quantity      1
unit_price    0
dtype: int64
```

`isna().sum()` counts the missing values in each column.

`describe()` gives the main statistics of a column:

```py
print(sales['quantity'].describe().round(2))
```

```text
count    11.00
mean      5.45
std       2.38
min       2.00
25%       3.50
50%       6.00
75%       6.50
max      10.00
Name: quantity, dtype: float64
```

The rows marked `25%`, `50%` and `75%` are percentiles. The `50%` row is the median.

`sales.info()` shows the columns, their types and the number of values in each, all at once. A text column has the type `str` in pandas 3, and `object` in older versions.

**Try it:** read `./data/weight-height.csv`. How many rows and columns does it have? What is the largest height, to 1 decimal place? ((10000, 3), 79.0 inches)

## Selecting Rows and Columns

```py
print(patients['Name'].tolist())  # ['Amina', 'Moses', 'Sarah', 'John']
print(patients[['Name', 'Weight']])
```

```text
['Amina', 'Moses', 'Sarah', 'John']
    Name  Weight
0  Amina      62
1  Moses      78
2  Sarah      55
3   John      70
```

One pair of brackets gives one column. For several columns, put a **list** of names inside the brackets, so there are two pairs.

Use `loc[row label, column name]` for one row or one value:

```py
print(patients.loc[1, 'Name'])    # Moses
print(patients.loc[1, 'Height'])  # 175
```

`iloc` works by position instead of label. `patients.iloc[0]` is the first row, and `patients.iloc[-1]` is the last.

## Filtering

Write a condition inside the brackets to keep only the rows where it is true:

```py
print(patients[patients['District'] == 'Kampala'])
```

```text
    Name District  Weight  Height
0  Amina  Kampala      62     165
2  Sarah  Kampala      55     160
```

To combine conditions, use `&` for "and", and `|` for "or". Put each condition in its own brackets:

```py
result = patients[(patients['Weight'] > 60) & (patients['Height'] < 173)]
print(result['Name'].tolist())  # ['Amina', 'John']
```

For text, `str.contains()` looks inside each value. `case=False` ignores capital letters:

```py
print(patients[patients['Name'].str.contains('a', case=False)]['Name'].tolist())  # ['Amina', 'Sarah']
```

**Try it:** from `sales`, show only the sales of bread with a quantity of 8 or more. How many are there? (2)

## Adding and Changing Columns

Adding a column is like adding a key to a dictionary. We can calculate it from other columns:

```py
patients['Height'] = patients['Height'] / 100  # centimetres to metres
patients['BMI'] = patients['Weight'] / patients['Height'] ** 2
patients['BMI'] = patients['BMI'].round(1)

print(patients)
```

```text
    Name District  Weight  Height   BMI
0  Amina  Kampala      62    1.65  22.8
1  Moses    Jinja      78    1.75  25.5
2  Sarah  Kampala      55    1.60  21.5
3   John     Gulu      70    1.72  23.7
```

Body mass index (BMI) compares weight in kilograms with height in metres. It is a rough guide for adults. Only a health worker can say what it means for one person.

To remove a column, use `patients.drop(columns=['BMI'])`. It gives a new table and leaves the old one unchanged, so store the result.

**Try it:** add a column `total` to `sales`. It is the quantity multiplied by the unit price.

## Correcting Data

Real data has mistakes. Here the birth years were typed as text:

```py
patients['Birth Year'] = ['2001', '1793', '1998', '1985']

patients['Birth Year'] = patients['Birth Year'].astype(int)
patients['Age'] = 2026 - patients['Birth Year']

print(patients[['Name', 'Birth Year', 'Age']])
```

```text
    Name  Birth Year  Age
0  Amina        2001   25
1  Moses        1793  233
2  Sarah        1998   28
3   John        1985   41
```

We cannot subtract text, so `astype(int)` changes it to whole numbers first.

Moses cannot be 233 years old. Use a filter to find impossible values:

```py
print(patients[patients['Age'] > 120]['Name'].tolist())  # ['Moses']
```

Someone probably typed 1793 instead of 1973. **Ask before you change it.** When Moses confirms the year, correct it with `loc`:

```py
patients.loc[1, 'Birth Year'] = 1973
patients['Age'] = 2026 - patients['Birth Year']

print(patients['Age'].tolist())  # [25, 53, 28, 41]
```

If you cannot find the true value, mark it as missing. Do not invent one.

### Missing Values

One sale of rice has no quantity:

```py
print(sales[sales['quantity'].isna()])
```

```text
         date  item  quantity  unit_price
6  2026-03-05  Rice       NaN        5500
```

You have two main choices:

| Choice | Code | Use it when |
| --- | --- | --- |
| Remove the row | `sales.dropna(subset=['quantity'])` | the record is useless without the value |
| Fill the value | `sales['quantity'].fillna(0)` | you know what an empty cell means |

We do not know how much rice was sold, so 0 would be wrong. We remove the row, and we should say so in our report:

```py
clean = sales.dropna(subset=['quantity']).copy()
clean['quantity'] = clean['quantity'].astype(int)
clean['total'] = clean['quantity'] * clean['unit_price']

print(len(clean))            # 11
print(clean['total'].sum())  # 307500
```

`copy()` makes `clean` a separate table.

## Sorting and Grouping

Which were the three biggest sales? Sort with the largest first:

```py
top = clean.sort_values('total', ascending=False)
print(top[['date', 'item', 'total']].head(3))
```

```text
          date   item  total
11  2026-03-07  Bread  60000
5   2026-03-04  Bread  48000
7   2026-03-05  Bread  36000
```

Which item earns the most? `groupby()` puts equal values together, then calculates one answer for each group:

```py
by_item = clean.groupby('item')['total'].sum().sort_values(ascending=False)
print(by_item)
```

```text
item
Bread    144000
Sugar     65000
Rice      49500
Soap      49000
Name: total, dtype: int64
```

Read the code as "group by item, take the total column, and add it up". You can use `mean()`, `max()` or `count()` instead of `sum()`.

`value_counts()` counts how often each value appears:

```py
print(clean['item'].value_counts()['Sugar'])  # 3
```

**Try it:** find the total sales for each date. Which day was the best? (2026-03-07, 93000)

## Drawing a Graph

```python
import matplotlib.pyplot as plt

by_item.plot(kind='bar', rot=0)
plt.title('Sales by item, 2 to 7 March 2026')
plt.xlabel('Item')
plt.ylabel('Sales (UGX)')
plt.tight_layout()
plt.show()
```

![A bar chart in which bread has the tallest bar, followed by sugar, rice and soap](../images/day25_sales_bar.png)

The graph shows quickly that bread earns more than twice as much as any other item.

## Saving the Result

```py
clean.to_csv('./data/clean_sales.csv', index=False)
```

`index=False` leaves out the row numbers. To save an Excel file, install `openpyxl` and use `clean.to_excel('clean_sales.xlsx', index=False)`.

## Common Mistakes

**1. Using `and` instead of `&`.** With pandas conditions, `and` gives a `ValueError`. Use `&`, and put brackets around each condition.

**2. Forgetting to store the result.** Most methods give a new table and do not change the old one:

```py
patients.sort_values('Age')
print(patients['Name'].tolist())  # ['Amina', 'Moses', 'Sarah', 'John']

patients = patients.sort_values('Age')
print(patients['Name'].tolist())  # ['Amina', 'Sarah', 'John', 'Moses']
```

**3. Misspelling a column name.** `sales['Item']` gives a `KeyError`, because the column is `item`. Print `sales.columns` to check.

**4. Changing a value with two pairs of brackets.** `patients['Age'][1] = 53` does not change the table in pandas 3. Use `patients.loc[1, 'Age'] = 53`.

## Summary

| Task | Code |
| --- | --- |
| Read a CSV file | `pd.read_csv('file.csv')` |
| First rows, size | `df.head()`, `df.shape` |
| One column, several columns | `df['item']`, `df[['item', 'total']]` |
| One value | `df.loc[1, 'item']` |
| Filter | `df[df['total'] > 20000]` |
| Add a column | `df['total'] = df['quantity'] * df['unit_price']` |
| Count missing values | `df.isna().sum()` |
| Sort | `df.sort_values('total', ascending=False)` |
| Group | `df.groupby('item')['total'].sum()` |
| Save | `df.to_csv('file.csv', index=False)` |

## Exercises

### Level 1

The file `data/hacker_news.csv` has posts from a technology news website.

1. Read the hacker_news.csv file from the data folder
2. Get the first five rows
3. Get the last five rows
4. Get the title column as a pandas Series
5. Count the number of rows and columns. ((20099, 7))

### Level 2

Use the same file.

1. Filter the titles which contain python, in capital or small letters. How many are there? (160)
2. Filter the titles which contain JavaScript, in capital or small letters. How many are there? (170)
3. Which post has the most points? Print its title and its points. (2553 points)
4. Explore the data and make sense of it. Write down three facts that you find.

### Level 3

Use `data/weight-height.csv`. The heights are in inches and the weights are in pounds.

1. Add a column with the height in centimetres (1 inch = 2.54 cm) and a column with the weight in kilograms (1 pound = 0.453592 kg).
2. Use `groupby()` to find the mean height and weight of men and women, to 1 decimal place. (women: 161.8 cm, 61.6 kg; men: 175.3 cm, 84.8 kg)
3. How many people are taller than 180 cm? How many of them are women? (1341, 12)

### Real-Life Practice

1. Use `data/shop_sales.csv`. Remove the row with the missing quantity, then answer the shop owner's questions:
   1. How many of each item were sold? (Bread 24, Rice 9, Soap 14, Sugar 13)
   2. What was the average value of one sale, to the nearest shilling? (27955)
   3. The profit is 10 percent of the sales. How much profit did each item make? (Bread 14400, Rice 4950, Soap 4900, Sugar 6500)
2. A teacher has these marks. Joel was absent for English:

    ```py
    marks = pd.DataFrame({
        'Name': ['Amina', 'Moses', 'Sarah', 'Joel', 'Ruth'],
        'Class': ['A', 'B', 'A', 'B', 'A'],
        'Maths': [72, 55, 90, 48, 66],
        'English': [65, 70, 84, None, 58],
    })
    ```

    Find the average Maths mark of each class (A 76.0, B 51.5), the learners who scored 60 or more in both subjects (Amina, Sarah), and the average English mark of those who wrote the test (69.25).
3. Record your own spending for one week in a CSV file, with the columns date, item, category and amount. Read it with pandas. Find the total for each category and draw a bar chart. What surprised you?

[<< Day 24](../24_Day_Statistics/24_statistics.md) | [Day 26 >>](../26_Day_Python_web/26_python_web.md)
