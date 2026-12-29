# Day 22 - Web Scraping

[<< Day 21](../21_Day_Classes_and_objects/21_classes_and_objects.md) | [Day 23 >>](../23_Day_Virtual_environment/23_virtual_environment.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- read simple HTML and find the parts you need
- extract text, links and tables with Beautiful Soup
- save the results as JSON or CSV
- download pages politely and handle failures
- collect data from several pages

**In this lesson:**

- [What is Web Scraping?](#what-is-web-scraping)
- [The Tools](#the-tools)
- [Understanding HTML](#understanding-html)
- [Starting with Our Own HTML](#starting-with-our-own-html)
- [Finding Elements](#finding-elements)
- [Extracting Text and Links](#extracting-text-and-links)
- [Extracting Every Record](#extracting-every-record)
- [Cleaning Values](#cleaning-values)
- [Saving the Results](#saving-the-results)
- [Extracting a Table](#extracting-a-table)
- [Downloading a Real Page](#downloading-a-real-page)
- [Scraping Several Pages](#scraping-several-pages)
- [When the Information Is Missing](#when-the-information-is-missing)
- [Common Problems](#common-problems)
- [Summary](#summary)
- [Exercises](#exercises)

## What is Web Scraping?

**Web scraping means using a program to collect information from web pages.** For example, you might collect book titles and prices, job titles and locations, news headlines, or information from a table.

A scraper usually follows these steps:

**Get the page → Find the information → Extract it → Clean it → Save it**

We will begin with HTML that we write ourselves, then use a practice website.

## The Tools

| Package | Purpose |
| --- | --- |
| Requests | downloads a web page |
| Beautiful Soup | finds and extracts information from its HTML |

**Windows:**

```sh
py -m pip install requests beautifulsoup4
```

**macOS:**

```sh
python3 -m pip install requests beautifulsoup4
```

We install `beautifulsoup4`, but we import it from `bs4`.

## Understanding HTML

HTML describes the structure of a web page. Information sits between **tags**:

```html
<article class="book">
    <h2>Learning Python</h2>
    <p class="price">£25.00</p>
    <a href="/books/learning-python">View book</a>
</article>
```

| HTML | Meaning |
| --- | --- |
| `<article>` | groups the information about one book |
| `<h2>` | a heading, here the book title |
| `<p>` | a paragraph of text |
| `class="price"` | a class name, which helps us find the element |
| `<a>` | a link |
| `href` | the address that the link goes to |

**Before writing a scraper, find the HTML elements that contain the information you need.** In a browser, right-click the information and choose **Inspect**.

**Try it:** open [Books to Scrape](https://books.toscrape.com/), right-click a price and inspect it. Which tag and class does it use? (a `p` tag with the class `price_color`)

## Starting with Our Own HTML

Our own HTML needs no internet and never changes, so it is good for learning. Type the examples in this lesson in the same file, in order:

```py
from bs4 import BeautifulSoup

html = '''
<html>
<head><title>Our Bookshop</title></head>
<body>
    <h1 id="page-title">Available Books</h1>
    <article class="product_pod">
        <h3><a href="books/learning-python.html" title="Learning Python">Learning Python</a></h3>
        <p class="price_color">£25.00</p>
    </article>
    <article class="product_pod">
        <h3><a href="books/understanding-classes.html" title="Understanding Classes">Understanding Classes</a></h3>
        <p class="price_color">£18.50</p>
    </article>
</body>
</html>
'''

soup = BeautifulSoup(html, 'html.parser')
print(soup.title.get_text())  # Our Bookshop
```

`BeautifulSoup` turns the HTML into something we can search. `'html.parser'` is the HTML reader that comes with Python.

## Finding Elements

`find()` gives the first match, or `None` if there is no match. `find_all()` gives all the matches:

```py
heading = soup.find('h1')
price = soup.find('p', class_='price_color')
cards = soup.find_all('article', class_='product_pod')

print(heading.get_text())  # Available Books
print(price.get_text())    # £25.00
print(len(cards))          # 2
```

We write `class_` because `class` already has a meaning in Python.

### CSS Selectors

A CSS selector is a short way to describe elements:

| Selector | What it selects |
| --- | --- |
| `h1` | all `<h1>` elements |
| `.price_color` | elements with the class `price_color` |
| `#page-title` | the element with the ID `page-title` |
| `article.product_pod` | articles with the class `product_pod` |
| `h3 a` | links inside `<h3>` elements |

Use `select_one()` for the first match and `select()` for all of them:

```py
print(soup.select_one('#page-title').get_text())  # Available Books

for price in soup.select('.price_color'):
    print(price.get_text())
```

```text
Available Books
£25.00
£18.50
```

The [Beautiful Soup documentation](https://www.crummy.com/software/BeautifulSoup/bs4/doc/) lists more ways to search.

## Extracting Text and Links

An element has text, which people see, and attributes, such as `href` and `title`:

```py
link = soup.select_one('h3 a')

print(link.get_text(strip=True))  # Learning Python
print(link.get('title'))          # Learning Python
print(link.get('href'))           # books/learning-python.html
```

`strip=True` removes spaces and new lines around the text. `get('href')` gives `None` if the attribute is missing.

### Completing a Link

`books/learning-python.html` is a **relative URL**. It is only the end of an address. `urljoin()` joins it to the address of the page:

```py
from urllib.parse import urljoin

print(urljoin('https://example.com/', 'books/learning-python.html'))
print(urljoin('https://example.com/shop/page.html', '../about.html'))
```

```text
https://example.com/books/learning-python.html
https://example.com/about.html
```

Do not join the strings yourself. `urljoin()` understands parts such as `../`. It only builds the address and does not visit it.

**Try it:** print the full address of every book in our HTML.

## Extracting Every Record

Now we collect each book as a dictionary. Save this code as **`book_parser.py`**:

```python
from urllib.parse import urljoin

from bs4 import BeautifulSoup


def extract_books(html, page_url):
    soup = BeautifulSoup(html, 'html.parser')
    cards = soup.select('article.product_pod')

    if not cards:
        raise ValueError('No books found. Check the page and the selectors.')

    books = []
    for card in cards:
        link = card.select_one('h3 a')
        price = card.select_one('.price_color')

        if link is None or not link.get('href'):
            raise ValueError('A book is missing its title link.')

        books.append({
            'title': link.get('title') or link.get_text(strip=True),
            'price': price.get_text(strip=True) if price else None,
            'url': urljoin(page_url, link['href']),
        })

    return books
```

Use it from your main file:

```py
from book_parser import extract_books

books = extract_books(html, 'https://example.com/')

for book in books:
    print(book['title'], '-', book['price'])
```

```text
Learning Python - £25.00
Understanding Classes - £18.50
```

Notice three decisions:

- **We work inside one card at a time.** This keeps each title with its own price, even if another book has no price.
- **A missing link gives a clear error,** because a book without a link is not useful to us.
- **A missing price becomes `None`, not 0.** A missing price does not mean that the book is free.

## Cleaning Values

A scraped price is text. To calculate with it, remove the currency sign and the commas:

```py
from decimal import Decimal

raw_price = '£1,200.50'
amount = Decimal(raw_price.replace('£', '').replace(',', ''))

print(amount)      # 1200.50
print(amount * 2)  # 2401.00
```

`Decimal` keeps money exact. A float can give small errors, such as `0.1 + 0.2 = 0.30000000000000004`.

Do not remove symbols without thinking, because they have a meaning:

| Value | Meaning |
| --- | --- |
| `70+` | at least 70 |
| `10:1` | a ratio |
| `25%` | a percentage |
| `£25.00` | an amount in one currency |

If you are not sure, keep the original text.

## Saving the Results

You saved JSON and CSV files on Day 19. `ensure_ascii=False` keeps signs such as `£` readable, and `DictWriter` writes a list of dictionaries as a table:

```py
import csv
import json

with open('books.json', 'w', encoding='utf-8') as file:
    json.dump(books, file, ensure_ascii=False, indent=2)

with open('books.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=['title', 'price', 'url'])
    writer.writeheader()
    writer.writerows(books)
```

The CSV file contains:

```text
title,price,url
Learning Python,£25.00,https://example.com/books/learning-python.html
Understanding Classes,£18.50,https://example.com/books/understanding-classes.html
```

Running the program again replaces both files.

## Extracting a Table

In HTML, `<tr>` is a row, `<th>` is a heading cell and `<td>` is a data cell:

```py
table_html = '''
<table id="students">
    <thead><tr><th>Name</th><th>Country</th></tr></thead>
    <tbody>
        <tr><td>Moses</td><td>Uganda</td></tr>
        <tr><td>Amina</td><td>Kenya</td></tr>
    </tbody>
</table>
'''

table_soup = BeautifulSoup(table_html, 'html.parser')
students = []

for row in table_soup.select('#students tbody tr'):
    cells = row.find_all('td')
    students.append({
        'name': cells[0].get_text(strip=True),
        'country': cells[1].get_text(strip=True),
    })

print(students)
```

```text
[{'name': 'Moses', 'country': 'Uganda'}, {'name': 'Amina', 'country': 'Kenya'}]
```

This works for simple tables. Tables with merged cells need more code.

**Try it:** add a third student to the table and run the code again. Did you need to change the loop?

## Downloading a Real Page

### Before You Scrape

- Read the website's terms, and check its `robots.txt` file, such as `https://example.com/robots.txt`. It tells programs which pages to avoid. It is not a replacement for permission.
- Use the website's API if it has one.
- Collect only what you need, and take care with information about people.
- Wait between requests.
- Never try to get around a login or a block.

[Books to Scrape](https://books.toscrape.com/) is a website made for practice. Its prices and ratings are not real.

```py
import requests

url = 'https://books.toscrape.com/'
headers = {'User-Agent': 'PythonLearningScraper/1.0'}

try:
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()
except requests.Timeout:
    print('The website took too long to respond.')
except requests.HTTPError as error:
    print('The website returned an error:', error)
except requests.RequestException as error:
    print('Could not download the page:', error)
else:
    real_books = extract_books(response.content, url)
    print('Books found:', len(real_books))
    print(real_books[0]['title'], '-', real_books[0]['price'])
```

```text
Books found: 20
A Light in the Attic - £51.77
```

- The `User-Agent` tells the website which program is visiting.
- `raise_for_status()` raises an error if the download failed. An error page is also HTML, so without this check we might scrape the wrong page.
- `response.content` is the page as bytes. Beautiful Soup then works out the correct characters.

The same `extract_books()` works, because our practice HTML used the same tags and classes as the real page.

## Scraping Several Pages

Long lists are split into pages. This is called **pagination**. A page usually has a link to the next one:

```html
<li class="next"><a href="catalogue/page-2.html">next</a></li>
```

The plan is:

1. Download the page and extract its records.
2. Find the next link, and complete it with the address of the **current** page.
3. Wait, then repeat until there is no next link or we reach our limit.

Save this as **`scrape_books.py`**, in the same folder as `book_parser.py`:

```python
import json
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from book_parser import extract_books


def scrape_books(start_url, max_pages=3):
    url = start_url
    books_by_url = {}

    with requests.Session() as session:
        session.headers.update({'User-Agent': 'PythonLearningScraper/1.0'})

        for page_number in range(max_pages):
            if page_number > 0:
                time.sleep(1)  # be polite: wait between pages

            response = session.get(url, timeout=15)
            response.raise_for_status()

            for book in extract_books(response.content, url):
                books_by_url[book['url']] = book  # the same URL is stored once

            soup = BeautifulSoup(response.content, 'html.parser')
            next_link = soup.select_one('li.next a')
            if next_link is None:
                break
            url = urljoin(url, next_link['href'])

    return list(books_by_url.values())


if __name__ == '__main__':
    try:
        books = scrape_books('https://books.toscrape.com/')
        with open('books.json', 'w', encoding='utf-8') as file:
            json.dump(books, file, ensure_ascii=False, indent=2)
        print(f'Saved {len(books)} books')
    except (requests.RequestException, ValueError, OSError) as error:
        print('Scraping failed:', error)
```

Running it prints:

```text
Saved 60 books
```

- **`max_pages`** is a limit, so the program always stops.
- **A session** uses the same connection and headers for every request.
- **The dictionary** removes duplicates, because each book's URL can be a key only once.
- **`if __name__ == '__main__':`** means "run this part only when this file is started directly, not when it is imported".

If a website replies with `429 Too Many Requests`, stop and slow down.

## When the Information Is Missing

Sometimes you see information in the browser, but it is not in the HTML you downloaded. The page may use **JavaScript** to add it later. Requests does not run JavaScript, and Beautiful Soup only reads the HTML we give it.

1. Check whether the website has an official API.
2. In the browser's **Inspect** window, open the **Network** tab to see where the data comes from.
3. Tools that control a real browser can also help. They are a topic for later.

## Common Problems

| Problem | What to check |
| --- | --- |
| `'NoneType' object has no attribute ...` | The selector found nothing. Check it before using the result. |
| Empty list | Is the selector correct? Is the information in the downloaded HTML? |
| Strange characters | Use `response.content`, not `response.text`. |
| A title has the wrong price | Extract both from the same card. |
| Duplicate records | Use something unique as a key, such as the URL. |
| Links do not work | Complete them with `urljoin()`. |
| The scraper suddenly stops working | The website may have changed its HTML. |
| `403` or `429` | Read the website's rules and slow down. Do not try to get around them. |

## Summary

| Task | Code |
| --- | --- |
| Download a page | `requests.get(url, timeout=15)` |
| Stop on a failed download | `response.raise_for_status()` |
| Read the HTML | `BeautifulSoup(response.content, 'html.parser')` |
| First match, all matches | `soup.select_one('h3 a')`, `soup.select('h3 a')` |
| Get the text | `element.get_text(strip=True)` |
| Get an attribute | `element.get('href')` |
| Complete a link | `urljoin(page_url, href)` |

## Exercises

### Level 1 - Find and Extract

1. Extract the heading from the sample bookshop HTML.
2. Print the title and link for each book.
3. Count the book cards.
4. Add a third book of your own and run the examples again.

### Level 2 - Handle and Save Data

1. Remove one book's price. Confirm that its price becomes `None`.
2. Remove a required title link. Confirm that the parser reports a clear error.
3. Save the sample books as JSON and CSV.
4. Add an availability field, such as `'In stock'`.
5. Add a third student row to the table example and extract it.

### Level 3 - Build a Small Scraper

1. Run the practice scraper with `max_pages=1`, then `max_pages=2`. (20 books, then 40 books)
2. Explain why the next-page link must use the current page URL as its base.
3. Explain how the dictionary removes duplicate book URLs.
4. Add the URL of the page and the time of collection to each record. Use `datetime.now(timezone.utc).isoformat()` for the time.
5. Save a downloaded page in a file, then parse that saved copy without downloading it again.
6. Clean the prices of the first 20 books and find the cheapest and the most expensive book.
7. Adapt the table parser to another page that allows it, after inspecting its HTML.

[<< Day 21](../21_Day_Classes_and_objects/21_classes_and_objects.md) | [Day 23 >>](../23_Day_Virtual_environment/23_virtual_environment.md)
