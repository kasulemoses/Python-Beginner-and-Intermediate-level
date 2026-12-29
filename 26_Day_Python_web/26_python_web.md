# Day 26 - Python for the Web with FastAPI

[<< Day 25](../25_Day_Pandas/25_pandas.md) | [Day 27 >>](../27_Day_Python_with_mongodb/27_python_with_mongodb.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- build a website with Python and FastAPI
- show changing data in HTML pages
- receive text from a form and work on it
- put your website on the internet

**In this lesson:**

- [How a Website Works](#how-a-website-works)
- [Setting Up the Project](#setting-up-the-project)
- [Your First Route](#your-first-route)
- [Values in the Address](#values-in-the-address)
- [HTML Pages](#html-pages)
- [One Layout for Every Page](#one-layout-for-every-page)
- [Building a Text Analyzer](#building-a-text-analyzer)
- [Putting It on the Internet](#putting-it-on-the-internet)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

## How a Website Works

When you open a web page, two programs talk to each other:

1. Your **browser** sends a **request**: "Please give me the page `/about`."
2. A **server** receives it, prepares the page and sends back a **response**.

Until now your programs ran once and stopped. A server keeps running and waits for requests. **FastAPI** is a Python package for writing servers. You write a function for each page, and FastAPI runs the right function for each request.

Today we build a website that counts the words in a text. On Day 27 we give it a database, and on Day 29 we give it an API.

## Setting Up the Project

You learned about virtual environments on [Day 23](../23_Day_Virtual_environment/23_virtual_environment.md). Open a terminal in your `30DaysOfPython` folder.

**macOS**

```sh
mkdir python_for_web
cd python_for_web
python3 -m venv venv
source venv/bin/activate
python -m pip install "fastapi[standard]"
```

**Windows (Command Prompt)**

```bat
mkdir python_for_web
cd python_for_web
py -m venv venv
venv\Scripts\activate
python -m pip install "fastapi[standard]"
```

Keep the quotation marks. `[standard]` also installs the server and the tools for forms and HTML pages.

At the end of this lesson, the folder will look like this:

```text
python_for_web
├── venv
├── main.py              the pages of the website
├── analysis.py          counts the words
├── requirements.txt     the packages we need
├── templates            the HTML files
│   ├── layout.html
│   ├── home.html
│   ├── about.html
│   ├── analyzer.html
│   └── result.html
└── static
    └── css
        └── main.css     colours and sizes
```

The finished project is in the [python_for_web](../python_for_web) folder of this course. It also has the files from Days 27 and 29. Write your own first, then compare.

## Your First Route

Create a file named `main.py`:

**`main.py`**

```python
from fastapi import FastAPI

app = FastAPI()


@app.get('/')
def home():
    return {'message': 'Welcome'}


@app.get('/about')
def about():
    return {'message': 'About us'}
```

Start the server:

```sh
fastapi dev main.py
```

Open <http://127.0.0.1:8000> in your browser. You will see `{"message":"Welcome"}`. Then open <http://127.0.0.1:8000/about>.

How it works:

- `app = FastAPI()` creates the website.
- `@app.get('/')` is a decorator, from [Day 14](../14_Day_Higher_order_functions/14_higher_order_functions.md). It connects an address to the function below it. This connection is called a **route**.
- `127.0.0.1` means "this computer". Only you can see the site for now.

The server restarts by itself every time you save the file. To stop it, press `Ctrl + C` in the terminal.

**Try it:** add a route `/contact` that returns a phone number. Save the file and open the page without restarting the server.

## Values in the Address

Part of an address can change. Put it in curly brackets, and use the same name in the function. Add this to `main.py`:

**`main.py` (add)**

```python
@app.get('/fare/{distance}')
def fare(distance: int):
    return {'distance': distance, 'fare': 1000 + distance * 500}
```

Open <http://127.0.0.1:8000/fare/8>:

```json
{"distance":8,"fare":5000}
```

`distance: int` is a **type hint**. It tells FastAPI to expect a whole number and to change the text `8` into the number `8`. Now open `/fare/far`. FastAPI refuses it and explains the problem. You did not write any code for that.

**See all your routes:** open <http://127.0.0.1:8000/docs>. FastAPI makes this page for you. Click a route, then **Try it out**, then **Execute**. We will use this page a lot on Days 28 and 29.

**Try it:** add a route `/greet/{name}` that returns a message such as `Hello Amina`. Which type hint does `name` need? (`str`)

## HTML Pages

People expect real pages, not dictionaries. Browsers read **HTML**, a language that marks each part of a page with tags:

| Tag | Meaning |
| --- | --- |
| `<h1>` | main heading |
| `<p>` | paragraph |
| `<ul>` and `<li>` | list, and one item of the list |
| `<a href="/about">` | link to another page |

We keep HTML in separate files called **templates**. A template can have gaps that Python fills in.

Create a folder named `templates`. In it, create `home.html`:

**`templates/home.html`**

```html
<h1>Welcome to 30 Days of Python</h1>
<p>It was built with:</p>
<ul>
  {% for tool in tools %}
  <li>{{ tool }}</li>
  {% endfor %}
</ul>
```

The template language is called **Jinja**. It has two kinds of brackets:

- `{{ tool }}` shows a value.
- `{% for ... %}` and `{% if ... %}` control the page. HTML has no indentation rules, so each one needs an end, such as `{% endfor %}`.

Now change `main.py`. Replace everything with this:

**`main.py`**

```python
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI(title='30 Days of Python')
templates = Jinja2Templates(directory='templates')


@app.get('/')
def home(request: Request):
    tools = ['Python', 'FastAPI', 'HTML', 'CSS']
    return templates.TemplateResponse(request, 'home.html', {'tools': tools})
```

`TemplateResponse` needs three things: the request, the name of the template, and a dictionary with the values for the gaps. Refresh the page to see a heading and a list.

**Try it:** add your favourite package to the `tools` list. You changed the page without touching the HTML.

## One Layout for Every Page

Every page needs the same menu and the same style. If you copy them into each file, a small change means editing every page. Write them once in a **layout** instead:

**`templates/layout.html`**

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Home{% endblock %} - 30 Days of Python</title>
    <link rel="stylesheet" href="/static/css/main.css">
  </head>
  <body>
    <header>
      <nav class="menu-container">
        <a class="brand-name nav-link" href="/">30 Days of Python</a>
        <ul class="nav-lists">
          <li class="nav-list"><a class="nav-link" href="/">Home</a></li>
          <li class="nav-list"><a class="nav-link" href="/about">About</a></li>
          <li class="nav-list"><a class="nav-link" href="/analyzer">Text Analyzer</a></li>
        </ul>
      </nav>
    </header>
    <main class="container">
      {% block content %}{% endblock %}
    </main>
  </body>
</html>
```

A `block` is an empty space that each page fills. Now each page has only its own part:

**`templates/home.html`**

```html
{% extends 'layout.html' %}

{% block content %}
<h1>Welcome to 30 Days of Python</h1>
<p>This website counts the words and characters in a text, and finds the most common words. Open the Text Analyzer to try it.</p>
<p>It was built with:</p>
<ul class="tech-lists">
  {% for tool in tools %}
  <li class="tech">{{ tool }}</li>
  {% endfor %}
</ul>
{% endblock %}
```

**`templates/about.html`**

```html
{% extends 'layout.html' %}

{% block title %}About{% endblock %}

{% block content %}
<h1>About 30 Days of Python</h1>
<p>This is a 30 days of Python programming challenge. If you have been coding this far, you are awesome. Congratulations on a job well done!</p>
{% endblock %}
```

The file `main.css` holds the colours and sizes. Files that never change, such as CSS and images, are called **static files**. Create the folders `static/css` and copy [main.css](../python_for_web/static/css/main.css) into it. You do not need to write the CSS yourself.

The last step is to tell FastAPI about the `static` folder. We do that in the next section.

## Building a Text Analyzer

The visitor types a text and clicks a button. The website answers with the number of words. We need three parts.

**1. A function that does the work.** It knows nothing about websites, so you can test it alone:

**`analysis.py`**

```python
import re
from collections import Counter


def analyze_text(text):
    words = re.findall(r"\w+(?:['’]\w+)*", text.lower())
    return {
        'characters': len(text),
        'words': len(words),
        'different_words': len(set(words)),
        'most_common': Counter(words).most_common(5),
    }
```

The pattern finds words, and keeps words such as *don't* in one piece. You met `re` on [Day 18](../18_Day_Regular_expressions/18_regular_expressions.md). Test the function in the Python shell. Start the shell in the project folder:

```py
from analysis import analyze_text

result = analyze_text('Rain, rain, go away!')
print(result['words'])  # 4
print(result['different_words'])  # 3
print(result['most_common'][0])  # ('rain', 2)
```

**2. A page with a form,** and a page for the result:

**`templates/analyzer.html`**

```html
{% extends 'layout.html' %}

{% block title %}Text Analyzer{% endblock %}

{% block content %}
<h1>Text Analyzer</h1>
<form action="/analyzer" method="post">
  <p><label for="content">Type or paste your text:</label></p>
  <textarea id="content" name="content" rows="12" required></textarea>
  <p><button class="btn" type="submit">Analyze</button></p>
</form>
{% endblock %}
```

**`templates/result.html`**

```html
{% extends 'layout.html' %}

{% block title %}Result{% endblock %}

{% block content %}
<h1>Text Analysis Result</h1>
<p>Characters: {{ result.characters }}</p>
<p>Words: {{ result.words }}</p>
<p>Different words: {{ result.different_words }}</p>

<h2>Most common words</h2>
<table class="result-table">
  <tr><th>Word</th><th>Times</th></tr>
  {% for word, count in result.most_common %}
  <tr><td>{{ word }}</td><td>{{ count }}</td></tr>
  {% endfor %}
</table>
<p><a href="/analyzer">Analyze another text</a></p>
{% endblock %}
```

In a template, `result.words` means the same as `result['words']`.

**3. Two routes.** A request has a **method** that says what the visitor wants:

- **GET** asks for a page. Opening an address always sends GET.
- **POST** sends data to the server. Our form sends POST, because of `method="post"`.

The same address can have one function for each method. This is the complete `main.py`:

**`main.py`**

```python
from fastapi import FastAPI, Form, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from analysis import analyze_text

app = FastAPI(title='30 Days of Python')
app.mount('/static', StaticFiles(directory='static'), name='static')
templates = Jinja2Templates(directory='templates')


@app.get('/')
def home(request: Request):
    tools = ['Python', 'FastAPI', 'HTML', 'CSS']
    return templates.TemplateResponse(request, 'home.html', {'tools': tools})


@app.get('/about')
def about(request: Request):
    return templates.TemplateResponse(request, 'about.html')


@app.get('/analyzer')
def show_form(request: Request):
    return templates.TemplateResponse(request, 'analyzer.html')


@app.post('/analyzer')
def analyze(request: Request, content: str = Form('')):
    result = analyze_text(content)
    return templates.TemplateResponse(request, 'result.html', {'result': result})
```

- `app.mount(...)` lets the browser open the files in the `static` folder.
- `content: str = Form('')` takes the text from the form. The name must match `name="content"` in the HTML. The empty text `''` is used if nothing was sent.

Open <http://127.0.0.1:8000/analyzer> and analyze this text:

```text
The rain came early this year. The maize is growing well, and the beans are growing too.
```

![The result page of the text analyzer](../images/day26_result.png)

**Try it:** analyze `<h1>Hello</h1>`. The word h1 is counted twice, but the page does not show a big heading. Jinja shows a visitor's text as ordinary text, never as part of the page. This protects your website.

## Putting It on the Internet

Your computer cannot serve the whole world, so we send the project to a **hosting** company. This is called **deploying**. [FastAPI Cloud](https://fastapicloud.com/) is made by the FastAPI team. In December 2026 it has a free plan for 3 small projects, with no bank card. Free plans change, so read the [pricing page](https://fastapicloud.com/pricing) first.

**1. List the packages** in a file named `requirements.txt`:

**`requirements.txt`**

```text
fastapi[standard]
```

**2. Leave out the `venv` folder.** It is large and works only on your computer. Create a file named `.fastapicloudignore` with one line:

**`.fastapicloudignore`**

```text
venv/
```

**3. Deploy:**

```sh
fastapi deploy
```

The first time, your browser opens so that you can create an account. When the command finishes, it shows the address of your website. Open it on your phone.

After you change the code, run `fastapi deploy` again. On the free plan the website sleeps when nobody uses it, so the first visit can be slow.

## Common Mistakes

**1. `Address already in use`.** The server is already running in another terminal. Stop it with `Ctrl + C`, or use another port: `fastapi dev main.py --port 8001`.

**2. `TemplateNotFound`.** The folder must be named `templates`, and you must start the server from the project folder.

**3. The page has no colours.** Check that the file is at `static/css/main.css` and that `app.mount(...)` is in `main.py`.

**4. `Method Not Allowed`.** The form sends POST, but the address has only a `@app.get` function. Add an `@app.post` function.

**5. The form data is always empty.** The `name` in the HTML and the name in the Python function are different.

## Summary

| Task | Code |
| --- | --- |
| Create the website | `app = FastAPI()` |
| Start the server | `fastapi dev main.py` |
| Add a page | `@app.get('/about')` |
| Value in the address | `@app.get('/fare/{distance}')` |
| Show a template | `templates.TemplateResponse(request, 'home.html', {...})` |
| Show a value in HTML | `{{ name }}` |
| Repeat in HTML | `{% for x in items %}` ... `{% endfor %}` |
| Receive a form | `@app.post('/analyzer')` and `Form('')` |
| Deploy | `fastapi deploy` |

## Exercises

### Level 1

1. Build the text analyzer from this lesson and run it on your computer.
2. Add a page `/contact` with its own template. Put a link to it in the menu. In how many files did you change the menu? (1)
3. Add a route `/area/{length}/{width}` that returns the area of a rectangle. Test it with `/area/5/4`. (20)

### Level 2

Improve the text analyzer. Use the rain and maize text from the lesson to check your answers.

1. Show the longest word. (growing)
2. Show the number of sentences. (2)
3. Leave out small words such as *the*, *and*, *is* and *are* from the most common words. Which word is now first? (growing, 2 times)
4. Show the reading time in minutes, for a person who reads 200 words per minute. How long does a text of 500 words take? (2.5 minutes)

### Level 3

1. Make a page `/fare` with a form for the distance. Show the fare on a result page. The fare is UGX 1,000 plus UGX 500 for each kilometre. What does a journey of 12 km cost? (UGX 7,000)
2. Show a clear message if the visitor types a negative distance.
3. Deploy your website, and send the address to a friend.

### Real-Life Practice

1. **Shop price list.** Store these items in `main.py` as a list of dictionaries: sugar 5,000 (20 in stock), soap 3,500 (0 in stock), rice 5,500 (12 in stock). Show them in an HTML table. Use `{% if %}` to write "Out of stock" beside an item with no stock. Below the table, show the value of all the stock. (UGX 166,000)
2. **Water bill.** A landlord charges UGX 4,000 for each unit of water, and UGX 2,000 for service. Make a form for the old and the new meter reading, and show the bill. What does a tenant pay when the meter moves from 130 to 142? (UGX 50,000) What should the page say if the new reading is smaller than the old one?
3. **Your own page.** Choose a real group that you know, such as a school club, a church choir or a small business. Build a website of three pages for it, and ask them what to improve.

[<< Day 25](../25_Day_Pandas/25_pandas.md) | [Day 27 >>](../27_Day_Python_with_mongodb/27_python_with_mongodb.md)
