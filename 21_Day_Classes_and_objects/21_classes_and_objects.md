# Day 21 - Classes and Objects

[<< Day 20](../20_Day_Python_package_manager/20_python_package_manager.md) | [Day 22 >>](../22_Day_Web_scraping/22_web_scraping.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- explain the difference between a class and an object
- write a class with data and methods
- reuse a class through inheritance
- use polymorphism, abstraction and encapsulation in small programs

**In this lesson:**

- [Classes and Objects](#classes-and-objects)
- [Creating a Class](#creating-a-class)
- [Methods](#methods)
- [Inheritance](#inheritance)
- [Polymorphism](#polymorphism)
- [Abstraction](#abstraction)
- [Encapsulation](#encapsulation)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

## Classes and Objects

A **class** is a plan. An **object** is a real thing made from that plan. One house plan can be used to build many houses, and each house can have its own colour.

An object keeps two things together:

- **attributes**: what it knows, such as a name or an age
- **methods**: what it can do, such as greet or save

You have used objects from the first day. `'hello'` is an object of the class `str`, and `upper()` is one of its methods:

```py
print(type('hello'))    # <class 'str'>
print('hello'.upper())  # HELLO
print(type([1, 2]))     # <class 'list'>
```

## Creating a Class

Write `class`, a name and a colon. Class names start with a capital letter, and each new word also starts with a capital: `Person`, `BankAccount`.

```py
class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city
```

`__init__` is called the **constructor**. It runs automatically whenever we create an object, and it stores the first values.

`self` means "this object". `self.name = name` means "store this name in this object".

### Creating Objects

Call the class like a function. We do not give a value for `self`, because Python does that for us:

```py
p1 = Person('Amina', 25, 'Kampala')
p2 = Person('Moses', 30, 'Jinja')

print(p1.name)  # Amina
print(p2.name)  # Moses
print(p2.city)  # Jinja
```

Each object has its own data. Changing one does not change the other:

```py
p1.city = 'Entebbe'

print(p1.city)  # Entebbe
print(p2.city)  # Jinja
```

**Try it:** write a class `Product` with a name and a price. Create two products from a shop you know, and print their prices.

## Methods

A method is a function inside a class. Its first parameter is always `self`, so that it can use the object's data:

```py
class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def person_info(self):
        return f'{self.name} is {self.age} years old and lives in {self.city}.'

p1 = Person('Amina', 25, 'Kampala')
print(p1.person_info())  # Amina is 25 years old and lives in Kampala.
```

### Default Values and Changing Data

Parameters can have default values, as in any function. A method can also change the object's data:

```py
class Person:
    def __init__(self, name, age=18, city='Kampala'):
        self.name = name
        self.age = age
        self.city = city
        self.skills = []

    def person_info(self):
        return f'{self.name} is {self.age} years old and lives in {self.city}.'

    def add_skill(self, skill):
        self.skills.append(skill)

p1 = Person('Amina')
p2 = Person('Moses', 30, 'Jinja')

p1.add_skill('HTML')
p1.add_skill('Python')

print(p1.person_info())  # Amina is 18 years old and lives in Kampala.
print(p1.skills)         # ['HTML', 'Python']
print(p2.skills)         # []
```

Every person starts with an empty skills list of their own.

### Printing an Object

If we print an object, we see something like `<__main__.Person object at 0x10804e510>`. Add a `__str__` method to show something useful:

```py
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f'{self.name}: UGX {self.price:,}'

print(Product('Sugar 1 kg', 5000))  # Sugar 1 kg: UGX 5,000
```

**Try it:** add a method `discount(percent)` to `Product`. It lowers the price. After a discount of 10 percent, the sugar should cost UGX 4,500. Use `//` so that the price stays a whole number.

## Inheritance

A student is a person with something extra. Instead of writing the person's code again, `Student` can **inherit** it. The class we inherit from is the **parent**, and the new class is the **child**:

```py
class Student(Person):
    pass

s1 = Student('Sarah', 17, 'Mbarara')
s1.add_skill('Drawing')

print(s1.person_info())  # Sarah is 17 years old and lives in Mbarara.
print(s1.skills)         # ['Drawing']
```

`Student` is empty, but it already has everything that `Person` has.

### Adding to the Parent and Overriding a Method

`super()` refers to the parent class. Use it to run the parent's `__init__`, then add what is new:

```py
class Student(Person):
    def __init__(self, name, age, city, school):
        super().__init__(name, age, city)
        self.school = school

    def person_info(self):
        return f'{super().person_info()} School: {self.school}.'

s1 = Student('Sarah', 17, 'Mbarara', 'Hill View')
print(s1.person_info())  # Sarah is 17 years old and lives in Mbarara. School: Hill View.
```

Writing a method again in the child class is called **overriding**. A student now uses the new `person_info()`, and an ordinary person still uses the old one.

**Try it:** write a class `Teacher` that inherits from `Person` and also stores a subject. Override `person_info()` to include the subject.

## Polymorphism

**Polymorphism means using the same method name with different objects, where each object can behave differently.**

For example, a dog and a cat can both `speak()`, but they make different sounds:

```py
class Animal:
    def speak(self):
        return 'An animal makes a sound'

class Dog(Animal):
    def speak(self):
        return 'Woof!'

class Cat(Animal):
    def speak(self):
        return 'Meow!'

animals = [Dog(), Cat()]

for animal in animals:
    print(animal.speak())
```

```text
Woof!
Meow!
```

The loop calls `speak()` in the same way for both objects. Python uses the version that belongs to each object. We can add another animal without changing the loop.

Overriding a parent method is one way to achieve polymorphism. Classes that are not related can also be used this way if they have the needed method.

## Abstraction

**Abstraction means giving someone a simple way to use something without making them handle all its internal steps.**

Think of a coffee machine. You press one button to make coffee. The machine heats the water, brews the coffee and pours it:

```py
class CoffeeMachine:
    def make_coffee(self):
        self._heat_water()
        self._brew_coffee()
        self._pour_coffee()
        print('Coffee is ready!')

    def _heat_water(self):
        print('Heating the water...')

    def _brew_coffee(self):
        print('Brewing the coffee...')

    def _pour_coffee(self):
        print('Pouring coffee into the cup...')

machine = CoffeeMachine()
machine.make_coffee()
```

```text
Heating the water...
Brewing the coffee...
Pouring coffee into the cup...
Coffee is ready!
```

The person using this class only calls `machine.make_coffee()`. They do not need to call each step or remember the correct order.

The methods that start with `_` are internal helpers. Python still allows us to call them, but the user of the class does not need to.

## Encapsulation

**Encapsulation means keeping data and the methods that work on it together in a class, and controlling how that data is changed.**

Python uses names to show how an attribute or method should be used:

| Name | Meaning |
| --- | --- |
| `balance` | **Public:** anyone may use it. |
| `_balance` | **Non-public by convention:** meant for use inside the class. Python still allows direct access. |
| `__balance` | **Private-style:** Python changes the stored name (*name mangling*), which helps to prevent accidental use and name clashes in child classes. |

Python has no `public` or `private` keywords. The same rules apply to methods, such as `deposit()`, `_helper()` and `__helper()`.

A bank account should not accept a deposit of zero or less. The `deposit()` method checks the amount before it changes the balance:

```py
class BankAccount:
    def __init__(self, owner):
        self.owner = owner    # public attribute
        self.__balance = 0    # private-style attribute

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError('Deposit must be greater than zero')
        self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount('Moses')
account.deposit(50000)

print(account.owner)          # Moses
print(account.get_balance())  # 50000

# print(account.__balance)    # AttributeError
```

**Private-style names are not a security feature.** The data can still be reached through its changed name. Use these names to prevent mistakes, not to hide passwords or other secrets. The [Python documentation](https://docs.python.org/3/tutorial/classes.html#private-variables) explains more.

**Try it:** add a `withdraw(amount)` method. It should raise a `ValueError` if the amount is zero or less, or greater than the balance. Withdraw 20000 and check that the balance is 30000.

### Quick Comparison

| Idea | Meaning |
| --- | --- |
| Inheritance | A child class reuses the code of a parent class. |
| Polymorphism | The same method call can behave differently for different objects. |
| Abstraction | A simple method hides the detailed steps. |
| Encapsulation | Data and its methods stay together, and changes are controlled. |
| Public and private names | Show which parts are for outside use and which are internal. |

## Common Mistakes

**1. Forgetting `self`.** Without it, calling the method gives a `TypeError`. Every method in this lesson needs `self` as its first parameter, and it uses the object's data as `self.name`, not `name`.

**2. Forgetting the brackets when creating an object.** `p = Person` only gives the class a second name. `p = Person('Amina')` creates an object.

**3. Sharing one list between all objects.** A list written directly in the class belongs to every object:

```py
class Basket:
    items = []  # wrong: shared by every basket

first = Basket()
second = Basket()
first.items.append('milk')

print(second.items)  # ['milk']
```

Create the list inside `__init__` with `self.items = []`, so that each object gets its own.

**4. Forgetting `super().__init__()` in a child class.** If the child has its own `__init__` and does not call the parent's, the parent's attributes are never created.

## Summary

| Task | Code |
| --- | --- |
| Create a class | `class Person:` |
| Store the first values | `def __init__(self, name):` |
| Create an object | `p = Person('Amina')` |
| Call a method | `p.person_info()` |
| Choose what `print()` shows | `def __str__(self):` |
| Inherit | `class Student(Person):` |
| Use the parent's version | `super().__init__(name)` |

## Exercises

### OOP Concepts

1. **Polymorphism:** Add a `Bird` class with a `speak()` method that returns `'Tweet!'`. Add a bird to the animals list and run the same loop. Expect three different sounds.
2. **Abstraction:** Add an internal `_add_milk()` method to `CoffeeMachine`. Make it print `'Adding milk...'` and call it inside `make_coffee()` before pouring. The person using the class should still only call `machine.make_coffee()`.
3. **Encapsulation:** Try depositing `0` into the bank account. Catch the `ValueError` using `try`/`except` and check that the balance is still `50000`.
4. **Public and private:** Change `account.owner` to another name and print it. Explain why we use `get_balance()` instead of `account.__balance`.

### Level 1

1. Python has a module called `statistics` that does statistical calculations. To practise writing classes, create your own class called Statistics. It takes a list of numbers and has a method for each of these: count, sum, min, max, range, mean, median, mode, variance, standard deviation and frequency distribution. Use the formulas for a whole population. As an extra challenge, add a percentile method.

    ```py
    ages = [31, 26, 34, 37, 27, 26, 32, 32, 26, 27, 27, 24, 32, 33, 27, 25, 26, 38, 37, 31, 34, 24, 33, 29, 26]
    data = Statistics(ages)

    print('Count:', data.count())  # 25
    print('Sum:', data.sum())  # 744
    print('Min:', data.min())  # 24
    print('Max:', data.max())  # 38
    print('Range:', data.range())  # 14
    print('Mean:', data.mean())  # 30 (29.76, rounded)
    print('Median:', data.median())  # 29
    print('Mode:', data.mode())  # {'mode': 26, 'count': 5}
    print('Standard Deviation:', data.std())  # 4.2
    print('Variance:', data.var())  # 17.5
    print('Frequency Distribution:', data.freq_dist())  # [(20.0, 26), (16.0, 27), (12.0, 32), ...]
    ```

    Each pair in the frequency distribution is (percentage, age). Then add a `describe()` method that returns all the results as text, one on each line.

### Level 2

1. Create a class called PersonAccount. It has firstname, lastname, incomes and expenses attributes. Incomes is a list of amounts with their descriptions, such as `('Salary', 900000)`, and so is expenses. Add the methods add_income, add_expense, total_income, total_expense, account_balance and account_info. Test it with a salary of 900000, a side job of 150000, rent of 400000 and transport of 120000. The balance should be 530000.
2. A boda-boda rider wants to track daily work. Write a class Rider with a name and a list of fares. Add methods to record a fare, find the total for the day, and find the average fare. Decide what the average should be when there are no fares yet. For fares of 2000, 3000, 5000 and 2000, the total is 12000 and the average is 3000.0.

[<< Day 20](../20_Day_Python_package_manager/20_python_package_manager.md) | [Day 22 >>](../22_Day_Web_scraping/22_web_scraping.md)
