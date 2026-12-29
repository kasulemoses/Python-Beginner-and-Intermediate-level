# Day 23 - Virtual Environments

[<< Day 22](../22_Day_Web_scraping/22_web_scraping.md) | [Day 24 >>](../24_Day_Statistics/24_statistics.md)

<sub>Adapted from <a href="https://github.com/Asabeneh/30-Days-Of-Python">30 Days Of Python</a> by Asabeneh Yetayeh</sub>

**After this lesson, you can:**

- explain why each project needs its own packages
- create, activate and leave a virtual environment on Windows and macOS
- save a project's packages and install them again on another computer

**In this lesson:**

- [Why Use a Virtual Environment?](#why-use-a-virtual-environment)
- [Creating an Environment](#creating-an-environment)
- [Activating the Environment](#activating-the-environment)
- [Installing Packages in the Environment](#installing-packages-in-the-environment)
- [Leaving the Environment](#leaving-the-environment)
- [Sharing the Project](#sharing-the-project)
- [Using the Environment in VS Code](#using-the-environment-in-vs-code)
- [Common Mistakes](#common-mistakes)
- [Summary](#summary)
- [Exercises](#exercises)

## Why Use a Virtual Environment?

Imagine two projects on one computer. An old school report program needs version 2 of a package, and a new shop report program needs version 3. If both share the same Python, installing one version breaks the other project.

A **virtual environment** is a private folder of packages for one project. It is like giving each learner their own toolbox instead of sharing one:

| Project | Its own environment contains |
| --- | --- |
| `school_reports` | pandas 2 |
| `shop_reports` | pandas 3 |

The tool for this, `venv`, comes with Python. There is nothing to install.

## Creating an Environment

We will prepare a project named `fastapi_project`. Open a terminal in your `30DaysOfPython` folder.

**Windows:**

```sh
mkdir fastapi_project
cd fastapi_project
py -m venv venv
```

**macOS:**

```sh
mkdir fastapi_project
cd fastapi_project
python3 -m venv venv
```

In the last command, the first `venv` is the tool. The second `venv` is the name of the new folder. You can choose another name, but many programmers use `venv` or `.venv`.

Check that the folder is there with `dir` on Windows or `ls` on macOS.

## Activating the Environment

Activating tells the terminal to use this project's Python and packages.

| Terminal | Command |
| --- | --- |
| Windows Command Prompt | `venv\Scripts\activate.bat` |
| Windows PowerShell | `venv\Scripts\Activate.ps1` |
| Windows Git Bash | `source venv/Scripts/activate` |
| macOS or Linux | `source venv/bin/activate` |

The name of the environment now appears at the start of the line:

```text
(venv) fastapi_project %
```

While `(venv)` is showing, the command is simply `python` on every computer.

> **If PowerShell says that running scripts is disabled,** use Command Prompt instead. In VS Code, click the small arrow beside the **+** in the terminal panel and choose **Command Prompt**.

**Try it:** run `python -m pip list` in your new environment. It shows only `pip`, because this toolbox is still empty.

## Installing Packages in the Environment

With the environment active, install FastAPI, a package for building websites. You will use it on [Day 26](../26_Day_Python_web/26_python_web.md):

```sh
python -m pip install fastapi
python -m pip freeze
```

The list shows FastAPI and the packages that FastAPI itself needs. Your list and version numbers may be a little different:

```text
annotated-doc==0.0.7
annotated-types==0.9.0
anyio==4.16.0
fastapi==0.170.2
idna==3.22
opentelemetry-api==1.46.2
pydantic==2.14.4
pydantic_core==2.50.5
starlette==1.11.2
typing-inspection==0.4.5
typing_extensions==4.16.0
```

You asked for one package, and `pip` installed eleven. These packages exist only inside this project.

## Leaving the Environment

When you finish working, type:

```sh
deactivate
```

`(venv)` disappears. Nothing is deleted. Next time, open the project folder and activate the environment again. You do not create it twice.

## Sharing the Project

The `venv` folder is large and works only on your computer, so we never share it. We share a **list** of packages instead.

**1. Save the list,** with the environment active:

```sh
python -m pip freeze > requirements.txt
```

**2. Tell Git to ignore the folder.** Create a file named `.gitignore` in the project folder with this line:

```text
venv/
```

**3. On the other computer,** create and activate a new environment, then install from the list:

```sh
python -m pip install -r requirements.txt
```

**Try it:** close the terminal, open a new one, and return to your project. Activate the environment without looking at your notes, then check that FastAPI is still there.

## Using the Environment in VS Code

Open the project folder in VS Code. Press `Ctrl + Shift + P` on Windows or `Command + Shift + P` on macOS, type **Python: Select Interpreter**, and choose the one that contains `venv`. VS Code then runs your files with this project's packages.

## Common Mistakes

**1. Installing before activating.** The package goes to the wrong place. Look for `(venv)` before you install anything.

**2. Getting `ModuleNotFoundError` for a package you installed.** You may be outside the environment, or VS Code may be using another Python. Activate the environment, or select the interpreter again.

**3. Moving or renaming the project folder.** The environment remembers its old location and may stop working. Delete the `venv` folder and create it again from `requirements.txt`.

**4. Saving your own files inside `venv`.** If you delete the environment, you lose them. Keep your code beside the folder, not in it.

## Summary

| Task | Windows Command Prompt | macOS |
| --- | --- | --- |
| Create | `py -m venv venv` | `python3 -m venv venv` |
| Activate | `venv\Scripts\activate.bat` | `source venv/bin/activate` |
| Install a package | `python -m pip install fastapi` | `python -m pip install fastapi` |
| Save the list | `python -m pip freeze > requirements.txt` | `python -m pip freeze > requirements.txt` |
| Install from the list | `python -m pip install -r requirements.txt` | `python -m pip install -r requirements.txt` |
| Leave | `deactivate` | `deactivate` |

## Exercises

1. Create a project directory with a virtual environment, based on the example above.
2. Create a second project named `prices_project` with its own environment. Install `requests` in it. Use `python -m pip list` in both projects to show that their packages are different.
3. Save the packages of `prices_project` in `requirements.txt`. Leave the environment, delete its `venv` folder, then build it again from the list.
4. A friend sends you a project. It runs on their computer, but on yours it says `ModuleNotFoundError: No module named 'fastapi'`. Their folder contains `main.py` and `requirements.txt`. Write down the commands you would type, in order.
5. Explain why we share `requirements.txt` but not the `venv` folder.

[<< Day 22](../22_Day_Web_scraping/22_web_scraping.md) | [Day 24 >>](../24_Day_Statistics/24_statistics.md)
