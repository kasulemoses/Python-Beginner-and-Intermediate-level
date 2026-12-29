# Day 28 - APIs

[<< Day 27](../27_Day_Python_with_mongodb/27_python_with_mongodb.md) | [Day 29 >>](../29_Day_Building_API/29_building_API.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- explain what an API is and when it is useful
- read an HTTP request and its response
- get data from an API with Python, and handle errors
- build a small API that reads data

**In this lesson:**

- [What is an API?](#what-is-an-api)
- [A Small API](#a-small-api)
- [Requests and Responses](#requests-and-responses)
- [Request Methods](#request-methods)
- [Status Codes](#status-codes)
- [Using an API from Python](#using-an-api-from-python)
- [Using a Public API](#using-a-public-api)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

## What is an API?

**API** stands for Application Programming Interface. It is a way for one program to ask another program for data or for a service.

Think of a shop with a counter. You ask for sugar, and the shopkeeper brings it. You do not walk into the store room, and you do not need to know how it is arranged. An API is the counter: it says what you may ask for, how to ask, and what you will get back.

A web page is made for people. An API is made for programs:

| | Web page | API |
| --- | --- | --- |
| Who uses it | a person | a program |
| What it returns | HTML, with colours and menus | data, usually JSON |

APIs are behind many things you use. A weather app asks a weather API. A shop website asks a payment API whether the customer has paid. One API can serve a website, a phone app and a report at the same time.

## A Small API

The best way to learn is to have your own API to test. In the `python_for_web` folder, with the virtual environment active, create this file:

**`prices.py`**

```python
from fastapi import FastAPI, HTTPException

app = FastAPI(title='Shop prices')

PRICES = {'sugar': 5000, 'soap': 3500, 'rice': 5500, 'bread': 6000}


@app.get('/prices')
def list_prices(max_price: int | None = None):
    if max_price is None:
        return PRICES
    return {item: price for item, price in PRICES.items() if price <= max_price}


@app.get('/prices/{item}')
def get_price(item: str):
    if item not in PRICES:
        raise HTTPException(status_code=404, detail='Item not found')
    return {'item': item, 'price': PRICES[item]}
```

Stop the server from Day 26 if it is running. Then start this one:

```sh
fastapi dev prices.py
```

Open these addresses in your browser:

| Address | Response |
| --- | --- |
| <http://127.0.0.1:8000/prices/soap> | `{"item":"soap","price":3500}` |
| <http://127.0.0.1:8000/prices?max_price=5000> | `{"sugar":5000,"soap":3500}` |
| <http://127.0.0.1:8000/prices/milk> | `{"detail":"Item not found"}` |

There are two ways to send a value in an address:

- **Path value:** `/prices/soap`. It names one thing. The name `item` is in the route's curly brackets.
- **Query value:** `/prices?max_price=5000`. It filters or changes a list. It comes after `?`, and the name `max_price` is only in the function. Join several values with `&`.

`int | None = None` means "a whole number, or nothing". It makes the value optional.

Everything these functions return becomes **JSON**, the text format you met on Day 19. It looks almost like a Python dictionary.

**Try it:** open <http://127.0.0.1:8000/docs> and run both routes from that page. Then type a word as the `max_price`. What does the API answer? (an error with the code 422)

## Requests and Responses

**HTTP** is the set of rules that browsers, programs and servers follow when they talk. The one who asks is the **client**. The one who answers is the **server**.

![HTTP request and response cycle](../images/http_request_response_cycle.png)

When you open `/prices/soap`, the client sends text like this:

```text
GET /prices/soap HTTP/1.1
Host: 127.0.0.1:8000
Accept: */*
```

The first line has the **method** (`GET`), the **path** and the HTTP version. The lines below it are **headers**, which give extra information. The server answers:

```text
HTTP/1.1 200 OK
content-length: 28
content-type: application/json

{"item":"soap","price":3500}
```

| Part | In the example | Meaning |
| --- | --- | --- |
| Status line | `200 OK` | did it work? |
| Headers | `content-type: application/json` | information about the answer |
| Empty line | | the headers end here |
| Body | `{"item":"soap","price":3500}` | the data |

A request can have a body too. A form sends its text in the body of a POST request.

**See it yourself:** open `/prices/soap` in Chrome, Edge or Firefox. Press `F12` (on a Mac: `Option + Command + I`), choose the **Network** tab and refresh the page. Click the first line to see the headers and the response.

**Try it:** open any website with the Network tab showing. How many requests does one page make?

## Request Methods

The method says what the client wants to do. Four methods cover most work with data. Together these actions are called **CRUD**:

| Method | CRUD action | Example |
| --- | --- | --- |
| GET | **R**ead | `GET /students` lists the students |
| POST | **C**reate | `POST /students` adds a student |
| PUT | **U**pdate | `PUT /students/15` replaces the details of student 15 |
| DELETE | **D**elete | `DELETE /students/15` removes student 15 |

The address names a thing, and the method is the action. An API built this way, with HTTP and usually JSON, is called a **REST API**.

GET must never change data. A browser or a search engine can repeat a GET request at any time. Imagine an address that deletes a student each time someone opens it!

**Try it:** which method and address would you use for these actions? List all books. Add a book. Delete book 7. (`GET /books`, `POST /books`, `DELETE /books/7`)

## Status Codes

Every response has a number that says what happened. The first digit gives the group:

| Group | Meaning | Common codes |
| --- | --- | --- |
| 2xx | It worked | `200` OK, `201` Created |
| 3xx | Look somewhere else | `301` Moved Permanently |
| 4xx | The client made a mistake | `400` Bad Request, `401` Unauthorized, `404` Not Found, `422` invalid data |
| 5xx | The server has a problem | `500` Internal Server Error, `503` Service Unavailable |

The difference between 4xx and 5xx helps you to find a problem. For 4xx, check your request. For 5xx, check the server. There is a [full list on MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status).

**Try it:** which code do you expect from `/prices/milk`? Check it in the Network tab. (404)

## Using an API from Python

Leave the server running. Open a **second** terminal, activate the virtual environment and install `requests`, which you know from Day 20:

```sh
python -m pip install requests
```

Create a file named `client.py`:

```py
import requests

base = 'http://127.0.0.1:8000'

response = requests.get(f'{base}/prices/soap', timeout=10)
print(response.status_code)  # 200
print(response.headers['content-type'])  # application/json

data = response.json()
print(data)  # {'item': 'soap', 'price': 3500}
print(data['price'] * 4)  # 14000
```

`response.json()` changes the JSON text into a Python dictionary. After that, you can work with it as usual.

Give query values as a dictionary. `requests` builds the address:

```py
response = requests.get(f'{base}/prices', params={'max_price': 5000}, timeout=10)
print(response.url)  # http://127.0.0.1:8000/prices?max_price=5000
print(response.json())  # {'sugar': 5000, 'soap': 3500}
```

Always check the status before you use the data. The internet can fail too, so handle both problems:

```py
def get_price(item):
    try:
        response = requests.get(f'{base}/prices/{item}', timeout=10)
    except requests.RequestException:
        return 'Cannot reach the server'
    if response.status_code == 404:
        return f'We do not sell {item}'
    if response.status_code != 200:
        return f'Problem: {response.status_code}'
    return response.json()['price']


print(get_price('rice'))  # 5500
print(get_price('milk'))  # We do not sell milk
```

**Try it:** stop the server and run `client.py` with only the function and the last two lines. What does it print? (Cannot reach the server, two times)

## Using a Public API

Many organisations share data through APIs. This one gives exchange rates, and it does not need an account:

```python
import requests

response = requests.get('https://open.er-api.com/v6/latest/USD', timeout=10)
response.raise_for_status()  # stops with an error if the status is 4xx or 5xx
data = response.json()

rate = data['rates']['UGX']
print(data['time_last_update_utc'])
print(f'1 US dollar = {rate:,.0f} shillings')
print(f'A phone of 120 dollars costs UGX {120 * rate:,.0f}')
```

The numbers change every day. On 29 December 2026, the rate was about 4,310 shillings. If you show these rates on a website, the owner asks you to add a link to [Exchange Rate API](https://www.exchangerate-api.com).

Before you use any public API, read its documentation and check:

- **Do you need a key?** An **API key** is like a password that says who you are. Keep it in the `.env` file, never in your code.
- **What are the limits?** Many APIs allow a certain number of requests each day. Save the answer and use it again when you can.
- **Can it change?** APIs stop or change their addresses. Your program should show a clear message when that happens.

**Try it:** convert 50,000 shillings to US dollars and to Kenyan shillings (`KES`). Hint: change to dollars first.

## Common Mistakes

**1. `JSONDecodeError`.** The response is not JSON. Often the address is wrong, or the server sent an error page. Print `response.status_code` and `response.text`.

**2. Not checking the status.** `requests` gives no error for a 404. `response.json()['price']` then fails with a `KeyError`.

**3. No `timeout`.** Without it, your program can wait forever for a silent server.

**4. `Cannot reach the server` on your own API.** The server is not running, or it uses another port.

**5. Putting secrets in the address.** Addresses are saved in the browser history and in server records. Never send a password or a key as a query value unless the documentation leaves no other way.

## Summary

| Task | Code |
| --- | --- |
| Path value | `/prices/{item}` |
| Optional query value | `def f(max_price: int \| None = None)` |
| Answer "not found" | `raise HTTPException(status_code=404, detail='...')` |
| Send a GET request | `requests.get(url, timeout=10)` |
| Add query values | `params={'max_price': 5000}` |
| Status | `response.status_code` |
| Data | `response.json()` |
| Stop on an error status | `response.raise_for_status()` |

## Exercises

### Level 1

1. In your own words, explain these terms to a friend: API, client, server, request, response.
2. Match each situation with a status code: a student was created; the address does not exist; the database is not running; the age was sent as a word. (201, 404, 503, 422)
3. In the address `https://example.com/books?author=Okot&limit=5`, what is the path, and what are the query values? (`/books`; author and limit)

### Level 2

Add these to `prices.py`, and test them in `/docs`.

1. A query value `min_price`, which works alone or together with `max_price`. Test it with a minimum of 5,000 and a maximum of 5,500. (sugar, rice)
2. A route `/total` with the query values `item` and `quantity`. What does it give for 3 packets of rice? (16,500)
3. If the quantity is less than 1, answer with the status code 400 and a clear message.

### Level 3

1. Write a program that asks for a shopping list, such as `soap, rice, milk`, and gets each price from your API. Print the total and the items that the shop does not sell. (UGX 9,000; milk)
2. Save the exchange rates in a JSON file. The next time the program runs, read the file if it was saved today, and call the API only if it was not.

### Real-Life Practice

1. **Weather for farmers.** [Open-Meteo](https://open-meteo.com/) gives free weather data without a key, for non-commercial use. Call `https://api.open-meteo.com/v1/forecast` with these query values: `latitude` 0.35, `longitude` 32.58, `daily` `precipitation_sum`, `timezone` `Africa/Kampala`. Print the rain expected on each of the next 7 days in Kampala, and mark the days with more than 10 mm.
2. **Boda-boda fares.** Build an API with the route `/fare` and the query values `distance` and `rain`. The fare is UGX 1,000 plus UGX 500 for each kilometre. When it rains, add UGX 1,000. What does a journey of 6 km cost in the rain? (UGX 5,000)
3. **Look around you.** Choose an app on your phone. Write down three requests that it probably sends to a server, with a method and an address for each.

[<< Day 27](../27_Day_Python_with_mongodb/27_python_with_mongodb.md) | [Day 29 >>](../29_Day_Building_API/29_building_API.md)
