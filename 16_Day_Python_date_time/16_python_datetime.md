# Day 16 - Date and Time

[<< Day 15](../15_Day_Python_type_errors/15_python_type_errors.md) | [Day 17 >>](../17_Day_Exception_handling/17_exception_handling.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- get today's date and the current time
- show a date in the format you need
- change text into a date
- find the time between two dates and work out future dates

**In this lesson:**

- [Getting the Current Date and Time](#getting-the-current-date-and-time)
- [Creating Dates and Times](#creating-dates-and-times)
- [Date to Text with strftime](#date-to-text-with-strftime)
- [Text to Date with strptime](#text-to-date-with-strptime)
- [Difference between Two Dates](#difference-between-two-dates)
- [Adding and Subtracting Time](#adding-and-subtracting-time)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

The built-in `datetime` module works with dates and times. We will use four parts of it:

| Name | Stores |
| --- | --- |
| `date` | a date: year, month, day |
| `time` | a time of day: hour, minute, second |
| `datetime` | a date and a time together |
| `timedelta` | a length of time, such as 3 days |

Import them at the top of your file:

```py
from datetime import date, time, datetime, timedelta
```

## Getting the Current Date and Time

```py
now = datetime.now()

print(now)           # e.g. 2026-12-29 14:45:30.120394
print(now.year)      # e.g. 2026
print(now.hour)      # e.g. 14
print(date.today())  # e.g. 2026-12-29
```

`now.timestamp()` gives the number of seconds since 1 January 1970 (UTC). Computers often store times this way.

## Creating Dates and Times

Give the values in order, from the largest to the smallest:

```py
independence = date(1962, 10, 9)
lesson_time = time(8, 30)
exam = datetime(2026, 11, 2, 9, 0)

print(independence)        # 1962-10-09
print(lesson_time)         # 08:30:00
print(exam)                # 2026-11-02 09:00:00
print(independence.month)  # 10
print(exam.day)            # 2
```

## Date to Text with strftime

`strftime()` turns a date into text in the format we choose:

```py
print(exam.strftime('%d/%m/%Y'))         # 02/11/2026
print(exam.strftime('%A, %d %B %Y'))     # Monday, 02 November 2026
print(exam.strftime('%H:%M'))            # 09:00
print(exam.strftime('%I:%M %p'))         # 09:00 AM
```

The most useful codes are:

| Code | Meaning | Example |
| --- | --- | --- |
| `%d` | day | `02` |
| `%m` | month as a number | `11` |
| `%B` | month name | `November` |
| `%b` | short month name | `Nov` |
| `%Y` | year | `2026` |
| `%A` | day of the week | `Monday` |
| `%H` | hour, 24-hour clock | `09` |
| `%I` | hour, 12-hour clock | `09` |
| `%M` | minute | `00` |
| `%S` | second | `00` |
| `%p` | AM or PM | `AM` |

The full list is in the [Python documentation](https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes).

**Try it:** a learner was born on 14 May 2008. Create the date and print the day of the week. Then do the same for your own birthday. (Wednesday)

## Text to Date with strptime

`strptime()` does the opposite. The format must match the text exactly, including spaces and commas:

```py
text = '5 December, 2026'
result = datetime.strptime(text, '%d %B, %Y')

print(result)         # 2026-12-05 00:00:00
print(result.date())  # 2026-12-05
```

To remember which is which: **f** is for **f**ormat, and **p** is for **p**arse, which means "read".

## Difference between Two Dates

Subtract one date from another to get a `timedelta`:

```py
start = date(2026, 2, 2)
end = date(2026, 5, 1)
difference = end - start

print(difference)       # 88 days, 0:00:00
print(difference.days)  # 88
```

**Try it:** Uganda became independent on 9 October 1962. How many days are there from that date to 9 October 2026? (23376)

## Adding and Subtracting Time

Use a `timedelta` to move a date forwards or backwards:

```py
borrowed = date(2026, 3, 25)

print(borrowed + timedelta(days=14))   # 2026-04-08
print(borrowed - timedelta(weeks=1))   # 2026-03-18

starts = datetime(2026, 3, 25, 8, 30)
print(starts + timedelta(hours=1, minutes=20))  # 2026-03-25 09:50:00
```

Python moves to the next month correctly for us.

**Try it:** a loan is given on 15 March 2026 and must be paid back after 90 days. When is it due? (2026-06-13)

## Common Mistakes

**1. Confusing `%m` and `%M`.** Small `%m` is the month, and capital `%M` is the minute.

**2. Using a format that does not match the text.** This raises a `ValueError`:

```py
# datetime.strptime('05-12-2026', '%d/%m/%Y')  # ValueError
print(datetime.strptime('05-12-2026', '%d-%m-%Y'))  # 2026-12-05 00:00:00
```

**3. Writing numbers with a zero in front.** `date(2026, 05, 12)` is a `SyntaxError`. Write `date(2026, 5, 12)`.

**4. Subtracting a `date` from a `datetime`.** Both must be the same type. Use `.date()` to get the date from a `datetime`.

## Summary

| Task | Code |
| --- | --- |
| Current date and time | `datetime.now()` |
| Today's date | `date.today()` |
| Create a date | `date(2026, 12, 5)` |
| Date to text | `d.strftime('%d/%m/%Y')` |
| Text to date | `datetime.strptime(text, '%d/%m/%Y')` |
| Days between dates | `(end - start).days` |
| Move a date | `d + timedelta(days=7)` |

## Exercises

1. Get the current day, month, year, hour, minute and timestamp from datetime module
2. Format the current date using this format: "%m/%d/%Y, %H:%M:%S")
3. Today is 5 December, 2019. Change this time string to time.
4. Calculate the time difference between now and new year.
5. Calculate the time difference between 1 January 1970 and now.
6. Think, what can you use the datetime module for? Examples:
   - Time series analysis
   - To get a timestamp of any activities in an application
   - Adding posts on a blog

### Real-Life Practice

1. A library book is due on 10 March 2026 and is returned on 17 March 2026. The fine is 500 shillings for each late day. Write a program to find the fine. There is no fine if the book is returned early. (3500)
2. A patient takes medicine every 8 hours, starting at 06:00. Print the times of the next three doses. (14:00, 22:00, 06:00)
3. A bus leaves at 07:45 and arrives at 13:20 on the same day. How long is the journey? Hint: use two `datetime` values. (5:35:00)

[<< Day 15](../15_Day_Python_type_errors/15_python_type_errors.md) | [Day 17 >>](../17_Day_Exception_handling/17_exception_handling.md)
