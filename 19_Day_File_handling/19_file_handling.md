# Day 19 - File Handling

[<< Day 18](../18_Day_Regular_expressions/18_regular_expressions.md) | [Day 20 >>](../20_Day_Python_package_manager/20_python_package_manager.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- read and write text files
- save data as JSON and load it again
- work with CSV tables, and read Excel and XML files
- avoid erasing a file by mistake

**In this lesson:**

- [Opening a File](#opening-a-file)
- [Writing to a File](#writing-to-a-file)
- [Reading Line by Line](#reading-line-by-line)
- [Deleting a File](#deleting-a-file)
- [JSON Files](#json-files)
- [CSV Files](#csv-files)
- [Excel Files](#excel-files)
- [XML Files](#xml-files)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

Variables disappear when a program ends. To keep data, we save it in a file.

The examples use the `files` folder of this course. Run them from the main course folder, so that paths such as `./files/notes.txt` work.

## Opening a File

Use `open()` together with `with`. The file is closed automatically when the indented code ends:

```py
with open('./files/reading_file_example.txt', encoding='utf-8') as file:
    text = file.read()

print(text)
```

```text
This is an example to show how to open a file and read.
This is the second line of the text.I love python
```

`encoding='utf-8'` makes sure that letters from every language are read correctly.

The second argument of `open()` is the **mode**:

| Mode | Meaning | If the file does not exist |
| --- | --- | --- |
| `'r'` | read (used if you give no mode) | error |
| `'w'` | write, **erasing** what was there | creates it |
| `'a'` | append: add to the end | creates it |
| `'x'` | create a new file | creates it (error if it already exists) |

In older code you may see `file = open(...)` followed later by `file.close()`. `with` is safer, because you cannot forget to close the file.

## Writing to a File

```py
with open('./files/notes.txt', 'w', encoding='utf-8') as file:
    file.write('Learn Python\n')
    file.write('Practise every day\n')
```

`write()` does not start a new line for us, so we add `\n`.

Use `'a'` to add more without losing the old text:

```py
with open('./files/notes.txt', 'a', encoding='utf-8') as file:
    file.write('Ask questions\n')
```

## Reading Line by Line

Loop through the file to get one line at a time. `strip()` removes the new line character at the end:

```py
with open('./files/notes.txt', encoding='utf-8') as file:
    for line in file:
        print(line.strip())
```

```text
Learn Python
Practise every day
Ask questions
```

To get all the lines in a list, use `read().splitlines()`:

```py
with open('./files/notes.txt', encoding='utf-8') as file:
    lines = file.read().splitlines()

print(lines)       # ['Learn Python', 'Practise every day', 'Ask questions']
print(len(lines))  # 3
```

**Try it:** write three shopping items to `shopping.txt`. Add one more item with `'a'`. Then read the file and print the items with numbers, starting from 1.

## Deleting a File

Check that the file exists first, because deleting a missing file raises an error. A deleted file does not go to the recycle bin:

```py
import os

if os.path.exists('./files/notes.txt'):
    os.remove('./files/notes.txt')
    print('Deleted')
else:
    print('The file does not exist')
```

```text
Deleted
```

## JSON Files

JSON is a text format for storing and sharing data. It looks very similar to Python dictionaries and lists.

Save a dictionary with `json.dump()`, and read it back with `json.load()`:

```py
import json

person = {'name': 'Amina', 'age': 25, 'skills': ['Python', 'SQL']}

with open('./files/person.json', 'w', encoding='utf-8') as file:
    json.dump(person, file, indent=4)

with open('./files/person.json', encoding='utf-8') as file:
    data = json.load(file)

print(data['name'])       # Amina
print(data['skills'][0])  # Python
```

`indent=4` makes the file easier for people to read.

To work with JSON as a **string** instead of a file, add an `s`: `dumps()` and `loads()`:

```py
text = json.dumps({'name': 'Moses', 'married': True})
print(text)            # {"name": "Moses", "married": true}

back = json.loads(text)
print(back['name'])    # Moses
```

JSON always uses double quotes, and writes `true`, `false` and `null` for `True`, `False` and `None`.

**Try it:** save a product with a name and a price as JSON. Load it, raise the price by 500, and save it again. Open the file to check the new price.

## CSV Files

CSV stores a table as text, with commas between the values. Spreadsheet programs can open it. `DictReader` uses the first row as the keys:

```py
import csv

with open('./files/csv_example.csv', encoding='utf-8') as file:
    for row in csv.DictReader(file):
        print(f"{row['name']} lives in {row['city']}, {row['country']}")
```

```text
Kasule Moses lives in Kampala, Uganda
Kiwanuka Alex lives in Nairobi, Kenya
Mwanza Musi lives in Dodoma, Tanzania
```

To write a CSV file, give the rows as lists:

```py
rows = [['name', 'mark'], ['Amina', 80], ['Moses', 75]]

with open('./files/marks.csv', 'w', newline='', encoding='utf-8') as file:
    csv.writer(file).writerows(rows)
```

`newline=''` prevents empty lines between the rows on Windows. Every value read from a CSV file is a string, so change numbers with `int()` or `float()`.

**Try it:** read the `marks.csv` file you just created and find the average mark. (77.5)

## Excel Files

Python needs an extra package to read Excel files. You will learn how to install packages on Day 20:

```sh
pip install openpyxl
```

```py
import openpyxl

workbook = openpyxl.load_workbook('./files/excel_example.xlsx')
sheet = workbook.active

for row in sheet.iter_rows(values_only=True):
    print(row)
```

```text
('name', 'country', 'city')
('Asabeneh', 'Finland', 'Helsinki')
```

## XML Files

XML stores data between tags, like HTML. You may meet it in older systems:

```py
import xml.etree.ElementTree as ET

root = ET.parse('./files/xml_example.xml').getroot()

print(root.tag)               # person
print(root.attrib)            # {'gender': 'male'}
print(root.findtext('city'))  # Helsinki
```

## Common Mistakes

**1. Opening a file with `'w'` when you wanted to add to it.** `'w'` erases the file as soon as it opens. Use `'a'` to add.

**2. Getting a `FileNotFoundError`.** The path starts from the folder where you run the program, not from the folder where the code is saved. Print `os.getcwd()` to check where you are.

**3. Reading the same file twice.** After `read()`, Python is at the end of the file, so a second `read()` gives an empty string. Store the text in a variable.

**4. Writing a number.** `file.write(25)` raises a `TypeError`. Use `file.write(str(25))`.

## Summary

| Task | Code |
| --- | --- |
| Read all the text | `file.read()` |
| Read line by line | `for line in file:` |
| Write or replace | `open(path, 'w')`, `file.write(text)` |
| Add to the end | `open(path, 'a')`, `file.write(text)` |
| Delete a file | `os.remove(path)` |
| Dictionary to a JSON file, and back | `json.dump(data, file)`, `json.load(file)` |
| Read a CSV file | `csv.DictReader(file)` |

## Exercises

### Level 1

1. Write a function which count number of lines and number of words in a text. All the files are in the data folder:
   1) Read obama_speech.txt file and count number of lines and words
   2) Read michelle_obama_speech.txt file and count number of lines and words
   3) Read donald_speech.txt file and count number of lines and words
   4) Read melina_trump_speech.txt file and count number of lines and words
2. Read the countries_data.json data file in data directory, create a function that finds the ten most spoken languages

   ```py
   # Your output should look like this
   print(most_spoken_languages('./data/countries_data.json', 10))
   [(91, 'English'),
   (45, 'French'),
   (25, 'Arabic'),
   (24, 'Spanish'),
   (9, 'Russian'),
   (9, 'Portuguese'),
   (8, 'Dutch'),
   (7, 'German'),
   (5, 'Chinese'),
   (4, 'Swahili')]

   # Your output should look like this
   print(most_spoken_languages('./data/countries_data.json', 3))
   [(91, 'English'),
   (45, 'French'),
   (25, 'Arabic')]
   ```

3. Read the countries_data.json data file in data directory, create a function that creates a list of the ten most populated countries

   ```py
   # Your output should look like this
   print(most_populated_countries('./data/countries_data.json', 10))

   [
   {'country': 'China', 'population': 1377422166},
   {'country': 'India', 'population': 1295210000},
   {'country': 'United States of America', 'population': 323947000},
   {'country': 'Indonesia', 'population': 258705000},
   {'country': 'Brazil', 'population': 206135893},
   {'country': 'Pakistan', 'population': 194125062},
   {'country': 'Nigeria', 'population': 186988000},
   {'country': 'Bangladesh', 'population': 161006790},
   {'country': 'Russian Federation', 'population': 146599183},
   {'country': 'Japan', 'population': 126960000}
   ]

   # Your output should look like this

   print(most_populated_countries('./data/countries_data.json', 3))
   [
   {'country': 'China', 'population': 1377422166},
   {'country': 'India', 'population': 1295210000},
   {'country': 'United States of America', 'population': 323947000}
   ]
   ```

### Level 2

1. Extract all incoming email addresses as a list from the email_exchanges_big.txt file.
2. Find the most common words in the English language. Call the name of your function find_most_common_words, it will take two parameters - a string or a file and a positive integer, indicating the number of words. Your function will return an array of tuples in descending order. Check the output

```py
    # Your output should look like this
    print(find_most_common_words('sample.txt', 10))
    [(10, 'the'),
    (8, 'be'),
    (6, 'to'),
    (6, 'of'),
    (5, 'and'),
    (4, 'a'),
    (4, 'in'),
    (3, 'that'),
    (2, 'have'),
    (2, 'I')]

    # Your output should look like this
    print(find_most_common_words('sample.txt', 5))

    [(10, 'the'),
    (8, 'be'),
    (6, 'to'),
    (6, 'of'),
    (5, 'and')]
```

3. Use the function, find_most_common_words to find:
   1) The ten most frequent words used in [Obama's speech](../data/obama_speech.txt)
   2) The ten most frequent words used in [Michelle's speech](../data/michelle_obama_speech.txt)
   3) The ten most frequent words used in [Trump's speech](../data/donald_speech.txt)
   4) The ten most frequent words used in [Melina's speech](../data/melina_trump_speech.txt)
4. Write a python application that checks similarity between two texts. It takes a file or a string as a parameter and it will evaluate the similarity of the two texts. For instance check the similarity between the transcripts of [Michelle's](../data/michelle_obama_speech.txt) and [Melina's](../data/melina_trump_speech.txt) speech. You may need a couple of functions, function to clean the text(clean_text), function to remove support words(remove_support_words) and finally to check the similarity(check_text_similarity). List of [stop words](../data/stop_words.py) are in the data directory
5. Find the 10 most repeated words in the romeo_and_juliet.txt
6. Read the [hacker news csv](../data/hacker_news.csv) file and find out:
   1) Count the number of lines containing python or Python
   2) Count the number lines containing JavaScript, javascript or Javascript
   3) Count the number lines containing Java and not JavaScript

### Real-Life Practice

1. A shop records its sales in a CSV file with the columns item and amount: soap 3500, rice 5000, soap 7000, rice 5000. Create the file, then find the total for each item. (soap 10500, rice 10000)
2. Write an expense tracker. Each time you run it, it asks for an amount, adds it as a new line in `expenses.txt`, and prints the total so far. Test it with 5000, 12000 and 3000. (20000)
3. Write a phone book that saves its contacts in `contacts.json`. When it starts, it loads the contacts if the file exists. It then adds a new contact and saves the file.

[<< Day 18](../18_Day_Regular_expressions/18_regular_expressions.md) | [Day 20 >>](../20_Day_Python_package_manager/20_python_package_manager.md)
