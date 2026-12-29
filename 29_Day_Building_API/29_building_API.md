# Day 29 - Building an API

[<< Day 28](../28_Day_API/28_API.md) | [Day 30 >>](../30_Day_Conclusions/30_conclusions.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- plan the addresses of an API
- check the data that people send
- create, read, update and delete data in MongoDB through an API
- test every part, and answer clearly when something goes wrong

**In this lesson:**

- [Planning the API](#planning-the-api)
- [Describing the Data](#describing-the-data)
- [Two Helper Functions](#two-helper-functions)
- [Reading: GET](#reading-get)
- [Creating: POST](#creating-post)
- [Updating: PUT](#updating-put)
- [Deleting: DELETE](#deleting-delete)
- [Adding the API to the Website](#adding-the-api-to-the-website)
- [Testing](#testing)
- [Before You Put It Online](#before-you-put-it-online)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

## Planning the API

Today we join everything: the website from Day 26, the database from Day 27 and the ideas from Day 28. We build an API that keeps information about students of 30 Days of Python.

Always plan on paper first. Which data? Which actions?

| Action | Method and address | Good answer | Problem |
| --- | --- | --- | --- |
| List students | `GET /api/v1/students` | 200 | |
| Get one student | `GET /api/v1/students/{student_id}` | 200 | 404 |
| Add a student | `POST /api/v1/students` | 201 | 422 |
| Change a student | `PUT /api/v1/students/{student_id}` | 200 | 404, 422 |
| Remove a student | `DELETE /api/v1/students/{student_id}` | 200 | 404 |

`v1` means version 1. If you later change the API in a way that breaks old programs, you can add `v2` and keep `v1` working.

You need `database.py` and the `.env` file from [Day 27](../27_Day_Python_with_mongodb/27_python_with_mongodb.md). The finished files are in the [python_for_web](../python_for_web) folder.

**Try it:** write the same table for a library that keeps books.

## Describing the Data

People send wrong data: a missing name, or a year written as a word. We describe the correct data once, in a class, and FastAPI checks every request for us. The class uses **Pydantic**, which was installed with FastAPI.

Create `students.py` in the `python_for_web` folder:

**`students.py`**

```python
from datetime import datetime, timezone

from bson import ObjectId
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from database import db

router = APIRouter(prefix='/api/v1/students', tags=['students'])


class Student(BaseModel):
    name: str = Field(min_length=1)
    country: str
    city: str
    birth_year: int = Field(ge=1900, le=2100)
    skills: list[str] = []
    bio: str = ''
```

- `Student` is a class, as on Day 21. Each line gives a field and its type.
- `Field(...)` adds rules. `ge` means "greater than or equal", and `le` means "less than or equal".
- `skills` and `bio` have default values, so they are optional. The other fields are required.
- `APIRouter` is a group of routes. It keeps the API in its own file, and `prefix` saves us from repeating the start of the address.

You can test the class without a server. Try it in the Python shell:

```py
from students import Student

student = Student(name='Amina', country='Uganda', city='Kampala', birth_year='2001')
print(student.birth_year + 1)  # 2002
print(student.skills)  # []
```

Pydantic changed the text `'2001'` into a number. If it cannot, it raises an error that names the field.

**Try it:** create a student with the birth year `'last year'`, and read the error.

## Two Helper Functions

MongoDB's `_id` is an `ObjectId`, and JSON has no such type. We need to change it in both directions. Add these functions to `students.py`:

**`students.py` (add)**

```python
def to_json(document):
    """Change the MongoDB _id into an ordinary text id."""
    document['id'] = str(document.pop('_id'))
    return document


def make_query(student_id):
    """Build a query from the id in the address."""
    if not ObjectId.is_valid(student_id):
        raise HTTPException(status_code=404, detail='Student not found')
    return {'_id': ObjectId(student_id)}
```

`make_query` checks the id first. `ObjectId('abc')` would raise an error, and the visitor would see "500 Internal Server Error" for a simple typing mistake.

## Reading: GET

**`students.py` (add)**

```python
@router.get('')
def list_students(city: str | None = None, limit: int = Query(20, ge=1, le=100)):
    query = {'city': city} if city else {}
    return [to_json(document) for document in db.students.find(query).limit(limit)]


@router.get('/{student_id}')
def get_student(student_id: str):
    document = db.students.find_one(make_query(student_id))
    if document is None:
        raise HTTPException(status_code=404, detail='Student not found')
    return to_json(document)
```

- `@router.get('')` uses only the prefix, so its address is `/api/v1/students`.
- `city` is a query value: `/api/v1/students?city=Kampala`.
- `limit` protects the server. Without it, one request could ask for a million students. `Query(20, ge=1, le=100)` means 20 by default, from 1 to 100.

## Creating: POST

**`students.py` (add)**

```python
@router.post('', status_code=201)
def create_student(student: Student):
    document = student.model_dump()
    document['created_at'] = datetime.now(timezone.utc)
    db.students.insert_one(document)
    return to_json(document)
```

`student: Student` tells FastAPI to read the JSON body and check it. Your function runs only if the data is correct. If it is not, FastAPI answers with 422 and explains which field is wrong.

`model_dump()` changes the object into a dictionary. The server adds the date itself, because we do not let people choose it. We answer with the new student, so the client learns the `id`.

## Updating: PUT

**`students.py` (add)**

```python
@router.put('/{student_id}')
def update_student(student_id: str, student: Student):
    query = make_query(student_id)
    result = db.students.update_one(query, {'$set': student.model_dump()})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail='Student not found')
    return to_json(db.students.find_one(query))
```

PUT replaces all the details, so send **all** the fields, not only the one that changes. An optional field that you leave out goes back to its default value. `created_at` stays the same, because it is not in the `Student` class.

We check `matched_count`, not `modified_count`. If someone sends the same details again, nothing is modified, but the student does exist.

## Deleting: DELETE

**`students.py` (add)**

```python
@router.delete('/{student_id}')
def delete_student(student_id: str):
    result = db.students.delete_one(make_query(student_id))
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail='Student not found')
    return {'result': 'student deleted'}
```

## Adding the API to the Website

Now tell `main.py` about the new file. Add these imports to the others at the top:

**`main.py` (add)**

```python
from fastapi.responses import JSONResponse
from pymongo.errors import PyMongoError

from students import router
```

Add this line below `app.mount(...)`:

**`main.py` (add)**

```python
app.include_router(router)
```

What happens if the database is not running? Without a plan, the visitor gets an unclear error. Add this at the end of the file:

**`main.py` (add)**

```python
# One clear answer when the database cannot be reached (Day 29)
@app.exception_handler(PyMongoError)
def database_error(request: Request, error: PyMongoError):
    print('Database error:', error)
    return JSONResponse({'detail': 'The database is not available'}, status_code=503)
```

FastAPI runs this function whenever a route has a MongoDB error. You see the full error in the terminal. The visitor sees only a short message, because the full error can contain private details. The text analyzer keeps working, because it does not use the database.

Start the server again:

```sh
fastapi dev main.py
```

## Testing

### In the browser

Open <http://127.0.0.1:8000/docs>. A browser's address bar can send only GET, but this page can send every method. You can also use a separate program such as [Postman](https://www.postman.com/downloads/).

![The student API in the docs page](../images/day29_docs.png)

1. Open **POST**, click **Try it out**, and send this:

    ```json
    {
      "name": "Amina",
      "country": "Uganda",
      "city": "Kampala",
      "birth_year": 2001,
      "skills": ["Python", "MongoDB"],
      "bio": "Learning to build websites"
    }
    ```

2. Check that the code is 201. Copy the `id` from the answer.
3. Open **GET** `/api/v1/students/{student_id}`, and paste the id.
4. Use **PUT** to change the city. Send all the fields.
5. Use **DELETE**, then **GET** the same id again. You should see 404.

### From Python

Any program can use your API now. Create `api_client.py`, and run it in a second terminal:

```py
import requests

base = 'http://127.0.0.1:8000/api/v1/students'

student = {'name': 'Brian', 'country': 'Uganda', 'city': 'Gulu', 'birth_year': 1998, 'skills': ['Python']}
response = requests.post(base, json=student, timeout=10)
print(response.status_code)  # 201
address = f"{base}/{response.json()['id']}"

student['city'] = 'Lira'
print(requests.put(address, json=student, timeout=10).json()['city'])  # Lira
print(len(requests.get(base, params={'city': 'Lira'}, timeout=10).json()))  # 1
```

`json=student` sends the dictionary as a JSON body. (If you run the file again, the last number grows, because it adds another Brian.)

A good test also tries wrong data:

```py
response = requests.post(base, json={'name': 'Sarah', 'birth_year': 'old'}, timeout=10)
print(response.status_code)  # 422
```

The answer names each problem:

```py
for problem in response.json()['detail']:
    print(problem['loc'][-1], '-', problem['msg'])
```

```text
country - Field required
city - Field required
birth_year - Input should be a valid integer, unable to parse string as an integer
```

Clean up at the end:

```py
print(requests.delete(address, timeout=10).json())  # {'result': 'student deleted'}
print(requests.get(address, timeout=10).status_code)  # 404
print(requests.get(f'{base}/abc', timeout=10).status_code)  # 404
```

**Try it:** ask for `?limit=0` and `?limit=500`. Which code do you get, and why? (422, because the limit must be from 1 to 100)

## Before You Put It Online

**This API has no login.** Anyone who knows the address can read, change and delete every student. That is fine for practice with invented data. Do not store real people's details in it. A real project needs accounts and permissions, and you can learn them later in the [FastAPI security guide](https://fastapi.tiangolo.com/tutorial/security/).

To put your practice project online, you need a database from Atlas, because the internet cannot reach the one on your computer.

1. Add the new packages to `requirements.txt`:

    **`requirements.txt`**

    ```text
    fastapi[standard]
    pymongo
    python-dotenv
    ```

2. The `.env` file is not sent to the host. Run `fastapi deploy`, then give the host your connection string as a secret:

    ```sh
    fastapi cloud env set --secret MONGODB_URI
    ```

    Paste the connection string when the command asks for the value.
3. Your host connects from a different IP address, so Atlas will refuse it at first. The address `0.0.0.0/0` in the Atlas access list allows every address. Use it only for practice data, with a long password, and remove it when you finish.

## Common Mistakes

**1. `422` when the data looks right.** Read `detail` in the answer. It names the field. JSON needs double quotes, and `true`, not `True`.

**2. `Object of type ObjectId is not JSON serializable`,** or another error about `ObjectId`. You returned a document without `to_json()`.

**3. The answer is `503`.** The server cannot reach the database. Look at the terminal for the full error, then use the list of mistakes on Day 27.

**4. Using a fixed route after a changing one.** FastAPI tries the routes from top to bottom. Put `/students/newest` above `/students/{student_id}`, or `newest` will be used as an id.

**5. Losing data with PUT.** You sent only the name and the required fields, and the skills disappeared. PUT replaces everything.

## Summary

| Task | Code |
| --- | --- |
| Describe the data | `class Student(BaseModel):` |
| Rules for a number | `Field(ge=1900, le=2100)` |
| Group of routes | `APIRouter(prefix='/api/v1/students')` |
| Use the group | `app.include_router(router)` |
| Read a JSON body | `def create_student(student: Student):` |
| Object to dictionary | `student.model_dump()` |
| Answer 201 | `@router.post('', status_code=201)` |
| Answer 404 | `raise HTTPException(status_code=404, detail='...')` |
| Send JSON from Python | `requests.post(url, json=data, timeout=10)` |

## Exercises

### Level 1

1. Build the student API and add three invented students in `/docs`.
2. Predict the status code, then test it: a student without a city, a birth year of 1700, an id that was deleted. (422, 422, 404)
3. Add an optional field `phone` to the class. Why is it a text and not a number? (A number loses the first 0, and we never calculate with it.)

### Level 2

1. Add a query value `skill` to the list, so that `?skill=Python` gives only students with that skill.
2. Sort the list by name.
3. Add the route `/api/v1/students/count`, which returns the number of students. Where must you put it in the file? (above `/{student_id}`)

### Level 3

1. Add a page `/students` to the website, with an HTML table of the names, cities and skills. Use a template from Day 26.
2. Add a form to that page to register a new student.
3. Add a **PATCH** route that changes only the fields that were sent. Hint: make a class whose fields are all optional, and use `model_dump(exclude_unset=True)`.

### Real-Life Practice

1. **Shop API.** Build an API for products with the fields `name`, `price` and `quantity`. The price and the quantity cannot be negative.
    1. Write the five CRUD routes.
    2. Add `POST /products/{product_id}/sell` with the query value `quantity`. It reduces the stock and returns the total price. Test it with rice at 5,500 shillings, 12 in stock: sell 5. (UGX 27,500; 7 left)
    3. If there is not enough stock, answer with 400 and change nothing. Test it by selling 8.
    4. Add a route that lists the products with fewer than 5 left.
2. **Library.** Build an API for a school library. A book has a title, an author and the name of the borrower, which is empty when the book is on the shelf. Add routes to borrow and to return a book. What should happen if someone borrows a book that is already out? (400, with a clear message)
3. **Be the tester.** Exchange projects with a friend. Send wrong data to each other's API and write down every unclear answer. Then improve your own.

[<< Day 28](../28_Day_API/28_API.md) | [Day 30 >>](../30_Day_Conclusions/30_conclusions.md)
