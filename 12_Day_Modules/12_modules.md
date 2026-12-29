# Day 12 - Modules

[<< Day 11](../11_Day_Functions/11_functions.md) | [Day 13 >>](../13_Day_List_comprehension/13_list_comprehension.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- put your functions in a module and use them in another file
- import a whole module or only what you need
- use common built-in modules such as `math`, `random` and `statistics`

**In this lesson:**

- [Creating a Module](#creating-a-module)
- [Importing a Module](#importing-a-module)
- [Importing Only What You Need](#importing-only-what-you-need)
- [Built-in Modules](#built-in-modules)
- [Exploring a Module](#exploring-a-module)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

A module is a Python file whose code we can use in another file. Modules keep a big program organised and let us reuse code instead of copying it.

## Creating a Module

Create a file named `mymodule.py`:

```python
# mymodule.py
gravity = 9.81

def generate_full_name(firstname, lastname):
    return f'{firstname} {lastname}'

def sum_two_nums(num1, num2):
    return num1 + num2
```

Create a second file named `main.py` in the **same folder**. The rest of the examples go in `main.py`.

**Try it:** add a function `percentage(part, whole)` to `mymodule.py`. Import it in `main.py` and find 45 as a percentage of 60. (75.0)

## Importing a Module

Write `import` and the file name without `.py`. Then use a dot to reach what is inside:

```py
import mymodule

print(mymodule.generate_full_name('Amina', 'Nakato'))  # Amina Nakato
print(mymodule.gravity)                                # 9.81
```

## Importing Only What You Need

With `from`, we import chosen names and use them without the module name:

```py
from mymodule import sum_two_nums, gravity

print(sum_two_nums(1, 9))  # 10
print(100 * gravity)       # 981.0
```

Use `as` to give a shorter or clearer name:

```py
from mymodule import generate_full_name as full_name

print(full_name('Moses', 'Okello'))  # Moses Okello
```

## Built-in Modules

Python comes with many modules. We import them in the same way, and there is nothing to install.

### math

```py
import math

print(math.pi)           # 3.141592653589793
print(math.sqrt(16))     # 4.0
print(math.floor(9.81))  # 9
print(math.ceil(9.81))   # 10
```

### statistics

```py
import statistics

ages = [20, 20, 24, 25, 26]

print(statistics.mean(ages))    # 23
print(statistics.median(ages))  # 24
print(statistics.mode(ages))    # 20
```

### random

The results are different each time you run the code:

```py
import random

print(random.random())                       # e.g. 0.5732 (from 0 up to, but not including, 1)
print(random.randint(5, 20))                 # e.g. 14 (5 and 20 are both possible)
print(random.choice(['red', 'green']))       # e.g. green
print(random.sample([1, 2, 3, 4, 5], 2))     # e.g. [4, 1] (no item is picked twice)
```

`random.shuffle(my_list)` mixes up a list. It changes the list itself and returns `None`.

### string

```py
import string

print(string.ascii_lowercase)  # abcdefghijklmnopqrstuvwxyz
print(string.digits)           # 0123456789
```

### os

`os` works with files and folders:

```py
import os

print(os.getcwd())          # e.g. /Users/amina/python (the current folder)

os.mkdir('practice')
print(os.path.exists('practice'))  # True

os.rmdir('practice')
print(os.path.exists('practice'))  # False
```

`os.rmdir()` removes only empty folders.

### sys

`sys.argv` is a list of the words typed after `python` when starting a program. Save this as `welcome.py`:

```py
import sys

print(f'Welcome, {sys.argv[1]}!')  # Welcome, Amina!
```

Run it in the terminal:

```sh
python welcome.py Amina
```

`sys.argv[0]` is the file name, so the first extra word is at index 1.

**Try it:** a school takes 130 learners on a trip in buses that carry 62 each. Use `math` to find how many buses it needs. Then use `random` to roll two dice and print their total. (3 buses)

## Exploring a Module

In the Python shell, `dir(math)` lists everything in the module and `help(math.sqrt)` explains one function.

## Common Mistakes

**1. Giving your file the same name as a built-in module.** If you save your program as `random.py`, then `import random` imports your own file.

**2. Importing everything with `*`.** `from math import *` hides where each name comes from, and can replace names you already use. Import only what you need.

**3. Keeping the files in different folders.** `import mymodule` works when `mymodule.py` is in the same folder as the program you run. Otherwise you get a `ModuleNotFoundError`.

## Summary

| Task | Code |
| --- | --- |
| Import a module | `import math` |
| Use something from it | `math.sqrt(16)` |
| Import one name | `from math import sqrt` |
| Rename on import | `from math import sqrt as root` |
| Random whole number | `random.randint(1, 6)` |
| Current folder | `os.getcwd()` |

## Exercises

### Level 1

1. Write a function which generates a six digit/character random_user_id. 
   ```py
     print(random_user_id()) 
     '1ee33d'
   ```
2. Modify the previous task. Declare a function named user_id_gen_by_user. It doesn’t take any parameters but it takes two inputs using input(). One of the inputs is the number of characters and the second input is the number of IDs which are supposed to be generated.
   
```py
print(user_id_gen_by_user()) # user input: 5 5
#output:
#kcsy2
#SMFYb
#bWmeq
#ZXOYh
#2Rgxf
   
print(user_id_gen_by_user()) # 16 5
#1GCSgPLMaBAVQZ26
#YD7eFwNQKNs7qXaT
#ycArC5yrRupyG00S
#UbGxOFI7UXSWAyKN
#dIV0SSUTgAdKwStr
```

3. Write a function named rgb_color_gen. It will generate rgb colors (3 values ranging from 0 to 255 each).
   
```py
print(rgb_color_gen())
# rgb(125,244,255) - the output should be in this form
```

### Level 2

1. Write a function list_of_hexa_colors which returns any number of hexadecimal colors in an array (six hexadecimal numbers written after #. Hexadecimal numeral system is made out of 16 symbols, 0-9 and first 6 letters of the alphabet, a-f. Check question 3 below for output examples).
1. Write a function list_of_rgb_colors which returns any number of RGB colors in an array.
1. Write a function generate_colors which can generate any number of hexa or rgb colors.

```py
   generate_colors('hexa', 3) # ['#a3e12f','#03ed55','#eb3d2b'] 
   generate_colors('hexa', 1) # ['#b334ef']
   generate_colors('rgb', 3)  # ['rgb(5, 55, 175)','rgb(50, 105, 100)','rgb(15, 26, 80)'] 
   generate_colors('rgb', 1)  # ['rgb(33,79, 176)']
   ```

### Level 3

1. Call your function shuffle_list, it takes a list as a parameter and it returns a shuffled list
1. Write a function which returns an array of seven random numbers in a range of 0-9. All the numbers must be unique.

### Real-Life Practice

1. Create a module `shop.py` with two functions: `add_vat(price)`, which adds 18 percent, and `get_change(price, paid)`. Use both in another file. Test a price of 10000, and change from 20000 for a price of 11800. (11800.0, 8200)
2. Eight customers enter a prize draw. Store their names in a list and choose three different winners at random.
3. The rainfall over five days was 12, 0, 5, 20 and 3 mm. Use `statistics` to find the mean and the median. (8, 5)

[<< Day 11](../11_Day_Functions/11_functions.md) | [Day 13 >>](../13_Day_List_comprehension/13_list_comprehension.md)
