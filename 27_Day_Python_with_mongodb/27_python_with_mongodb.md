# Day 27 - Python with MongoDB

[<< Day 26](../26_Day_Python_web/26_python_web.md) | [Day 28 >>](../28_Day_API/28_API.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- explain when a program needs a database
- connect Python to MongoDB without showing your password
- add, find, change and delete data
- search, sort and count data with conditions

**In this lesson:**

- [Why a Database?](#why-a-database)
- [Words to Know](#words-to-know)
- [Getting a Database](#getting-a-database)
- [Connecting from Python](#connecting-from-python)
- [Adding Documents](#adding-documents)
- [Finding Documents](#finding-documents)
- [Finding with Conditions](#finding-with-conditions)
- [Sorting, Limiting and Counting](#sorting-limiting-and-counting)
- [Changing Documents](#changing-documents)
- [Deleting Documents](#deleting-documents)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

## Why a Database?

On Day 19 you saved data in files. A file is fine for one person and a little data. Now imagine a school website. Fifty teachers save marks at the same time, and someone asks for the learners from one town. With files, one person's work can overwrite another's, and every search reads the whole file.

A **database** is a program that stores data safely, serves many people at once and finds data quickly.

There are two main families:

| | SQL database | NoSQL database |
| --- | --- | --- |
| Stores data in | tables with fixed columns | often in flexible documents |
| Examples | PostgreSQL, MySQL, SQLite | MongoDB |
| Good for | data with a fixed structure and many connections | data that varies from item to item |

Both are widely used. Today we use **MongoDB**, because its documents look like Python dictionaries.

## Words to Know

| MongoDB | SQL | Meaning | Example |
| --- | --- | --- | --- |
| database | database | all the data of one project | `thirty_days_of_python` |
| collection | table | a group of similar items | `students` |
| document | row | one item | one student |
| field | column | one piece of information | `city` |

One document:

```json
{"name": "Amina", "country": "Uganda", "city": "Kampala", "age": 22}
```

## Getting a Database

Choose **one** option.

### Option A: online with MongoDB Atlas

Atlas runs the database for you. The free size never expires, and a website on the internet can use it. You need an internet connection while you work.

1. Create an account at [mongodb.com](https://www.mongodb.com/) and log in.
2. Create a cluster. Choose the **Free** size and the region nearest to you. A cluster is the computer that keeps your databases.
3. Create a **database user**, with a username and a password. Use only letters and digits in the password, because signs such as `@` and `/` cause problems later. This is not the password of your Atlas account.
4. Add your **current IP address** to the access list. Atlas refuses connections from addresses that are not on the list.
5. Click **Connect**, choose **Drivers**, then **Python**, and copy the **connection string**. It looks like this:

```text
mongodb+srv://amina:<db_password>@cluster0.abcde.mongodb.net/
```

Replace `<db_password>`, with its brackets, with the password of the database user. The buttons on the website can change, but the steps stay the same.

### Option B: on your own computer

This works without the internet after installation.

**macOS,** with [Homebrew](https://brew.sh/):

```sh
brew tap mongodb/brew
brew trust mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

If your Homebrew does not know the command `trust`, skip that line.

**Windows:** download the installer from the [MongoDB Community page](https://www.mongodb.com/try/download/community). Choose **Complete**, and keep **Install MongoDB as a Service** selected.

The connection string is always the same:

```text
mongodb://localhost:27017
```

## Connecting from Python

We continue in the `python_for_web` folder from Day 26. Activate the virtual environment and install two packages:

```sh
python -m pip install pymongo python-dotenv
```

`pymongo` talks to MongoDB. `python-dotenv` reads settings from a file.

The connection string contains your password, so **never write it in your code**. Anyone who sees the code could then read or delete your data. Create a file named `.env` in the project folder instead:

```text
MONGODB_URI=mongodb+srv://amina:your_password@cluster0.abcde.mongodb.net/
```

Tell Git to ignore this file. Your `.gitignore` needs these lines:

**`.gitignore`**

```text
venv/
.env
__pycache__/
.fastapicloud/
```

The last line is a folder that `fastapi deploy` creates.

Now create the file that connects. The rest of the project will import `db` from it:

**`database.py`**

```python
import os

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()  # reads the .env file
uri = os.environ.get('MONGODB_URI', 'mongodb://localhost:27017')

client = MongoClient(uri, connect=False, tz_aware=True, serverSelectionTimeoutMS=5000)
db = client['thirty_days_of_python']
```

- `os.environ.get()` takes the connection string from the settings. The second value is used when there is no `.env` file.
- `connect=False` waits until we need the database. `tz_aware=True` keeps the time zone with every date.
- `serverSelectionTimeoutMS=5000` gives up after 5 seconds.

Test the connection. Create a file named `practice.py`, and type today's examples in it:

```py
from database import client, db

client.admin.command('ping')
print('Connected')  # Connected
```

If you see an error after 5 seconds, read [Common Mistakes](#common-mistakes).

## Adding Documents

`insert_one()` adds one document. The first line empties the collection, so that you can run the file many times:

```py
db.students.drop()

result = db.students.insert_one({'name': 'Amina', 'country': 'Uganda', 'city': 'Kampala', 'age': 22})
print(result.acknowledged)  # True
```

We never created the database or the `students` collection. MongoDB makes them when the first document arrives.

`insert_many()` adds a list of documents:

```py
db.students.insert_many([
    {'name': 'Brian', 'country': 'Uganda', 'city': 'Gulu', 'age': 34},
    {'name': 'Sarah', 'country': 'Uganda', 'city': 'Mbarara', 'age': 28},
    {'name': 'Joel', 'country': 'Uganda', 'city': 'Kampala', 'age': 250},
    {'name': 'Wanjiru', 'country': 'Kenya', 'city': 'Nairobi', 'age': 25, 'skills': ['Python', 'Excel']},
])
print(db.students.count_documents({}))  # 5
```

Only Wanjiru has a `skills` field. MongoDB allows this. Joel's age is a typing error, and we will correct it later.

**Try it:** add yourself with `insert_one()`. Then remove the line again and run the file, so that your answers match the lesson.

## Finding Documents

`find_one()` gives one document, as a dictionary:

```py
student = db.students.find_one({'name': 'Amina'})
print(student['city'])  # Kampala
```

Print the whole document, and you will see a field that you did not add:

```text
{'_id': ObjectId('6b33aebe90bd98836eac6e9c'), 'name': 'Amina', 'country': 'Uganda', 'city': 'Kampala', 'age': 22}
```

`_id` is different for every document. MongoDB creates it, because two students can have the same name. Your value will be different.

To find a document by its `_id`, change the text into an `ObjectId` first:

```py
from bson import ObjectId

text_id = str(student['_id'])
same_student = db.students.find_one({'_id': ObjectId(text_id)})
print(same_student['name'])  # Amina
```

If nothing matches, `find_one()` gives `None`:

```py
print(db.students.find_one({'name': 'Peter'}))  # None
```

`find()` gives all the documents that match. Use a loop:

```py
for student in db.students.find():
    print(student['name'], student['city'])
```

```text
Amina Kampala
Brian Gulu
Sarah Mbarara
Joel Kampala
Wanjiru Nairobi
```

The second value chooses the fields: `1` means show. `_id` always comes unless you write `0`:

```py
for student in db.students.find({}, {'_id': 0, 'name': 1, 'country': 1}):
    print(student)
```

```text
{'name': 'Amina', 'country': 'Uganda'}
{'name': 'Brian', 'country': 'Uganda'}
{'name': 'Sarah', 'country': 'Uganda'}
{'name': 'Joel', 'country': 'Uganda'}
{'name': 'Wanjiru', 'country': 'Kenya'}
```

**Try it:** print the name and age of every student, without the `_id`.

## Finding with Conditions

The dictionary inside `find()` is called a **query**. With two fields, both must match:

```py
query = {'country': 'Uganda', 'city': 'Kampala'}
for student in db.students.find(query):
    print(student['name'])
```

```text
Amina
Joel
```

For other comparisons, use an **operator**. Operators start with `$`:

| Operator | Meaning | Example |
| --- | --- | --- |
| `$gt`, `$gte` | greater than, greater than or equal | `{'age': {'$gt': 30}}` |
| `$lt`, `$lte` | less than, less than or equal | `{'age': {'$lt': 25}}` |
| `$ne` | not equal | `{'country': {'$ne': 'Uganda'}}` |
| `$in` | one of a list | `{'city': {'$in': ['Gulu', 'Mbarara']}}` |
| `$or` | at least one condition | `{'$or': [{'city': 'Gulu'}, {'age': 22}]}` |

```py
for student in db.students.find({'age': {'$gt': 30}}):
    print(student['name'], student['age'])
```

```text
Brian 34
Joel 250
```

A field that holds a list matches when the list contains the value:

```py
print(db.students.find_one({'skills': 'Excel'})['name'])  # Wanjiru
```

**Try it:** find the students from 22 to 28 years old. Use `$gte` and `$lte` together. (Amina, Sarah, Wanjiru)

## Sorting, Limiting and Counting

`sort()` puts the documents in order. Add `-1` to start with the largest. `limit()` stops after a number of documents:

```py
for student in db.students.find().sort('name'):
    print(student['name'], end=' ')
print()

for student in db.students.find().sort('age', -1).limit(2):
    print(student['name'], student['age'])
```

```text
Amina Brian Joel Sarah Wanjiru 
Joel 250
Brian 34
```

`count_documents()` counts, and `distinct()` gives each different value once:

```py
print(db.students.count_documents({'city': 'Kampala'}))  # 2
print(sorted(db.students.distinct('city')))  # ['Gulu', 'Kampala', 'Mbarara', 'Nairobi']
```

**Try it:** who is the youngest student? Use `sort()` and `limit()`. (Amina)

## Changing Documents

Nobody is 250 years old. `update_one()` needs two dictionaries: which document, and what to change:

```py
result = db.students.update_one({'name': 'Joel'}, {'$set': {'age': 25}})
print(result.modified_count)  # 1
print(db.students.find_one({'name': 'Joel'})['age'])  # 25
```

`$set` changes only the fields that you name. The others stay the same.

`update_many()` changes every document that matches. `$inc` adds to a number, which is useful for stock and points:

```py
result = db.students.update_many({'country': 'Uganda'}, {'$inc': {'age': 1}})
print(result.modified_count)  # 4
print(db.students.find_one({'name': 'Amina'})['age'])  # 23
```

**Try it:** Brian moves to Lira. Change his city, then print his document.

## Deleting Documents

`delete_one()` removes the first document that matches:

```py
result = db.students.delete_one({'name': 'Joel'})
print(result.deleted_count)  # 1
print(db.students.count_documents({}))  # 4
```

`delete_many()` removes every match. Deleted data does not come back, so count first with the same query:

```py
query = {'country': 'Kenya'}
print(db.students.count_documents(query))  # 1

db.students.delete_many(query)
print(db.students.count_documents({}))  # 3
```

`drop()` removes the whole collection:

```py
db.students.drop()
print(db.students.count_documents({}))  # 0
```

## Common Mistakes

**1. `ServerSelectionTimeoutError`.** Python cannot reach the database. With Atlas, check your internet connection and the access list. Your IP address may have changed since yesterday. On your own computer, check that MongoDB is running.

**2. `Authentication failed`.** The username or password in `.env` is wrong. Use the database user, not your Atlas account, and remove the `<` and `>` brackets.

**3. Forgetting `$set`.** `update_one({'name': 'Joel'}, {'age': 25})` gives a `ValueError`. Write `{'$set': {'age': 25}}`.

**4. Searching for an `_id` as text.** `find_one({'_id': '6b33...'})` gives `None`. Use `ObjectId('6b33...')`.

**5. An empty query with `delete_many()`.** `delete_many({})` removes every document. Always count first.

**6. Adding the same data twice.** Each run of `insert_many()` adds new copies. In a practice file, empty the collection at the start.

## Summary

| Task | Code |
| --- | --- |
| Add one, add many | `insert_one({...})`, `insert_many([...])` |
| Find one, find all | `find_one(query)`, `find(query)` |
| Choose fields | `find({}, {'_id': 0, 'name': 1})` |
| Compare | `{'age': {'$gt': 30}}` |
| Sort and limit | `find().sort('age', -1).limit(2)` |
| Count | `count_documents(query)` |
| Change | `update_one(query, {'$set': {...}})` |
| Add to a number | `update_one(query, {'$inc': {...}})` |
| Delete | `delete_one(query)`, `delete_many(query)` |

## Exercises

### Level 1

Use a new collection, `db.books`.

1. Insert these books with `insert_many()`: *Things Fall Apart*, 1958; *Song of Lawino*, 1966; *Weep Not, Child*, 1964; *Kintu*, 2014. Use the fields `title` and `year`.
2. Print the title of every book.
3. Count the books. (4)
4. Find the year of *Kintu*. (2014)

### Level 2

Use the same books.

1. Print the books from before 1965. (*Things Fall Apart*, *Weep Not, Child*)
2. Print the books from the newest to the oldest. Which one is second? (*Song of Lawino*)
3. Add the field `'read': False` to every book with one command. How many books changed? (4)
4. You finished *Kintu*. Change its `read` field to `True`, then count the books that you have not read. (3)

### Level 3

1. Read `data/countries_data.json` from this course and insert all the countries in `db.countries`. How many are there? (250)
2. How many countries use English? The field `languages` is a list. (91)
3. Print the three countries with the most people. (China, India, United States of America)

The file is some years old, so its populations are not the latest ones.

### Real-Life Practice

1. **Shop stock.** Insert these products in `db.products`:

    | name | price | quantity |
    | --- | --- | --- |
    | Sugar | 5000 | 20 |
    | Soap | 3500 | 4 |
    | Rice | 5500 | 12 |
    | Salt | 1000 | 3 |

    1. Which products have fewer than 5 left? (Soap, Salt)
    2. A customer buys 6 packets of rice. Use `$inc` with a negative number. How many are left? (6)
    3. What is the value of all the stock now? (UGX 150,000)
    4. Change the query so that a sale happens only if there is enough stock. Test it by selling 10 packets of salt. What is `modified_count`? (0)
2. **Coffee deliveries.** Four farmers bring coffee to a store: Okello 45 kg, Nakato 60 kg, Okello 30 kg, Auma 52 kg. Save each delivery as one document. How many kilograms did Okello bring? (75) Who brought the largest single delivery? (Nakato)
3. **Your own records.** Think of a notebook that someone you know writes in every day. Which collection would you make? Which fields? Insert five invented examples, and answer one useful question with a query.

[<< Day 26](../26_Day_Python_web/26_python_web.md) | [Day 28 >>](../28_Day_API/28_API.md)
