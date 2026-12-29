# Day 20 - Python Package Manager

[<< Day 19](../19_Day_File_handling/19_file_handling.md) | [Day 21 >>](../21_Day_Classes_and_objects/21_classes_and_objects.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- install, check and remove packages with pip
- save a list of the packages a project needs
- read text and JSON data from the internet
- create your own package

**In this lesson:**

- [What is pip?](#what-is-pip)
- [Installing a Package](#installing-a-package)
- [Managing Packages](#managing-packages)
- [Sharing a List of Packages](#sharing-a-list-of-packages)
- [Modules You Already Have](#modules-you-already-have)
- [Reading Data from the Internet](#reading-data-from-the-internet)
- [Creating Your Own Package](#creating-your-own-package)
- [Useful Packages](#useful-packages)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

## What is pip?

On Day 12 you used modules that come with Python. Other people have also written code and shared it for free. We download that code as a **package**, so that we do not have to write everything ourselves.

**pip** is the tool that installs packages. It comes with Python and downloads from a website called [PyPI](https://pypi.org/).

Type pip commands in the **terminal**, not in a Python file and not after `>>>`. Check that pip works.

**Windows:**

```sh
py -m pip --version
```

**macOS:**

```sh
python3 -m pip --version
```

You will often see the short form `pip install ...`. Writing `py -m pip` or `python3 -m pip` is safer, because the package goes to the same Python that runs your programs.

## Installing a Package

NumPy is a popular package for working with many numbers at once.

**Windows:**

```sh
py -m pip install numpy
```

**macOS:**

```sh
python3 -m pip install numpy
```

Now you can import it. Suppose a shop raises all its prices by 500 shillings:

```py
import numpy

prices = numpy.array([2000, 3500, 5000])

print(prices + 500)  # [2500 4000 5500]
print(prices * 2)    # [ 4000  7000 10000]
```

With a normal list you would need a loop. You will learn more about NumPy on Day 24 and pandas on Day 25.

> **If you see `externally-managed-environment`,** your computer is protecting its own copy of Python. Do not force the installation. Create a virtual environment first, as shown on [Day 23](../23_Day_Virtual_environment/23_virtual_environment.md), then install the package there.

## Managing Packages

The commands below use `python3`. On Windows, type `py` instead.

| Task | Command |
| --- | --- |
| See all installed packages | `python3 -m pip list` |
| See details about one package | `python3 -m pip show numpy` |
| Install a chosen version | `python3 -m pip install numpy==2.6.0` |
| Update a package | `python3 -m pip install --upgrade numpy` |
| Remove a package | `python3 -m pip uninstall numpy` |
| List packages with their versions | `python3 -m pip freeze` |

**Try it:** install a package named `cowsay`, then run `import cowsay` and `cowsay.cow('Hello')` in the Python shell. Use pip to find its version, then remove it.

## Sharing a List of Packages

If you send your project to a friend, they need the same packages. Save the list in a file named `requirements.txt`:

```sh
python3 -m pip freeze > requirements.txt
```

The file has one package on each line, such as `numpy==2.6.0`. Your friend installs everything with one command:

```sh
python3 -m pip install -r requirements.txt
```

## Modules You Already Have

Before installing a package, check whether Python already includes what you need. For example, `webbrowser` opens web pages, and there is nothing to install:

```python
import webbrowser

pages = ['https://www.python.org', 'https://pypi.org']

for page in pages:
    webbrowser.open_new_tab(page)
```

## Reading Data from the Internet

On Day 19 you read data from files. The `requests` package reads data from a web address, called a **URL**. Install it with `python3 -m pip install requests`.

```py
import requests

url = 'https://raw.githubusercontent.com/kasulemoses/Python-Beginner-and-Intermediate-level/master/files/example.txt'
response = requests.get(url, timeout=10)

print(response.status_code)  # 200
print(response.text)         # I love python!
```

`requests.get()` asks for the page and gives back a **response**. `timeout=10` stops waiting if the server is silent for 10 seconds.

| Code | Gives |
| --- | --- |
| `response.status_code` | a number that says what happened |
| `response.text` | the content as text |
| `response.json()` | JSON content as Python lists and dictionaries |
| `response.headers` | information about the response, such as its type and date |

The most common status codes are `200` (success), `403` (not allowed), `404` (page not found) and `500` (the server has a problem).

### Reading JSON

Many programs share data as JSON through an **API** (Application Programming Interface). An API is a web address made for programs, not for people. This file of country data works in the same way:

```py
url = 'https://raw.githubusercontent.com/kasulemoses/Python-Beginner-and-Intermediate-level/master/data/countries_data.json'
response = requests.get(url, timeout=10)
countries = response.json()

print(len(countries))  # 250

for country in countries:
    if country['name'] == 'Uganda':
        print(country['capital'], country['languages'])
```

```text
250
Kampala ['English', 'Swahili']
```

The population figures in this file are several years old. Use them for practice only.

### When the Request Fails

The internet may be off, or the address may be wrong. Use what you learned on Day 17. `raise_for_status()` turns a bad status code into an error:

```py
def download(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException:
        return 'Could not download the page'
    return response.text

base = 'https://raw.githubusercontent.com/kasulemoses/Python-Beginner-and-Intermediate-level/master/files/'

print(download(base + 'example.txt'))  # I love python!
print(download(base + 'missing.txt'))  # Could not download the page
```

**Try it:** print the capital and the currency of Kenya, Tanzania and Rwanda from the country data.

## Creating Your Own Package

A package is a folder of related modules. Follow these steps:

1. In your `30DaysOfPython` folder, create a folder named `mypackage`.
2. Inside it, create an empty file named `__init__.py`. It tells Python that the folder is a package.
3. Create the two modules below in the same folder.

```python
# mypackage/arithmetics.py
def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total


def subtract(a, b):
    return a - b


def multiple(a, b):
    return a * b


def division(a, b):
    return a / b


def remainder(a, b):
    return a % b


def power(a, b):
    return a ** b
```

```python
# mypackage/greet.py
def greet_person(firstname, lastname):
    return f'{firstname} {lastname}, welcome to 30DaysOfPython Challenge!'
```

The folder now looks like this:

```text
30DaysOfPython
├── main.py
└── mypackage
    ├── __init__.py
    ├── arithmetics.py
    └── greet.py
```

Use the package in `main.py`, which is **beside** the folder and not inside it:

```py
from mypackage import arithmetics
from mypackage.greet import greet_person

print(arithmetics.add_numbers(12000, 8500, 4000))  # 24500
print(arithmetics.subtract(50000, 24500))          # 25500
print(greet_person('Amina', 'Nakato'))
```

```text
24500
25500
Amina Nakato, welcome to 30DaysOfPython Challenge!
```

**Try it:** add a module named `money.py` with a function `format_ugx(amount)`. `format_ugx(25500)` should return `'UGX 25,500'`. Hint: `f'{amount:,}'` puts commas in a number.

## Useful Packages

| Work | Package | What it does |
| --- | --- | --- |
| Internet | `requests` | sends requests to websites and APIs |
| Reading web pages | `beautifulsoup4` | finds information in HTML (Day 22) |
| Websites | `flask`, `django` | builds websites; Flask is smaller, Django includes more |
| Databases | `SQLAlchemy` | works with SQL databases from Python |
| Numbers | `numpy`, `scipy` | fast calculations and scientific tools |
| Tables of data | `pandas` | cleans and analyses data (Day 25) |
| Machine learning | `scikit-learn`, `tensorflow`, `keras` | finds patterns and makes predictions |
| Desktop windows | `PyQt6` | builds desktop programs; Python also includes `tkinter` |

## Common Mistakes

**1. Typing `pip install` after `>>>`.** This gives a `SyntaxError`. Leave the shell with `exit()`, then type the command in the terminal.

**2. Misspelling the package name.** Anyone can publish on PyPI, and some harmful packages use names close to famous ones. Check the spelling before you press Enter.

**3. Installing a package but still seeing `ModuleNotFoundError`.** The package may have gone to a different Python. Install it with `py -m pip` or `python3 -m pip`.

**4. Mixing up the install name and the import name.** They are sometimes different. We install `beautifulsoup4` but import `bs4`.

## Summary

| Task | Code |
| --- | --- |
| Install | `python3 -m pip install numpy` |
| Remove | `python3 -m pip uninstall numpy` |
| Save the list of packages | `python3 -m pip freeze > requirements.txt` |
| Install from the list | `python3 -m pip install -r requirements.txt` |
| Read a URL | `requests.get(url, timeout=10)` |
| Get JSON data | `response.json()` |
| Use your own package | `from mypackage import arithmetics` |

## Exercises

1. Read this URL and find the 10 most frequent words: `https://www.gutenberg.org/cache/epub/1513/pg1513.txt` (*Romeo and Juliet*)
2. The heights, in centimetres, of 8 learners are 152, 160, 158, 171, 149, 165, 160 and 155. Use NumPy or the `statistics` module to find the min (149), max (171), mean (158.75) and median (159).
3. Read the [countries data](https://raw.githubusercontent.com/kasulemoses/Python-Beginner-and-Intermediate-level/master/data/countries_data.json) and find
   1. the 10 most populated countries
   2. the 10 most spoken languages
   3. the total number of languages in the countries data
4. Make a frequency table that shows how many countries use each currency in the same data.
5. A shop records its sales in shillings: 12000, 8500, 30000 and 4500. Add a module named `sales.py` to `mypackage` with functions that return the total (55000), the average (13750.0) and the largest sale (30000). Use it from another file.

[<< Day 19](../19_Day_File_handling/19_file_handling.md) | [Day 21 >>](../21_Day_Classes_and_objects/21_classes_and_objects.md)
