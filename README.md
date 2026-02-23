# AI Web Research Tool

A beginner-friendly Python tool that searches the web (duckduckgo) and summarizes results for any topic you type in.

---

# Files

| `research_tool_simple.py` | The actual program — run this! |
| `README.md` | This file — your guide |

---

# How to Run It

Open Terminal, navigate to your project folder, and run:

```
python3 research_tool_simple.py
```

Then type any topic when it asks and press **Enter**.

---

# How the Code Works (Plain English)

```
You type a topic
       ↓
search() asks DuckDuckGo for 3 results
       ↓
summarize() grabs the first 3 sentences from each result
       ↓
run() prints everything out neatly
```

---

# Key Python Concepts Used

**Variables** — a named box that stores a value
```python
topic = "Raptors history"
```

**Functions** — a reusable block of code that does one job
```python
def greet(name):
    print(f"Hello {name}")
```

**f-strings** — lets you insert variables inside a string using `{ }`
```python
name = "Prany"
print(f"Hello {name}")  # prints: Hello Prany
```

**Lists** — a collection of items stored in order, using `[ ]`
```python
fruits = ["apple", "banana", "cherry"]
```

**Dictionaries** — stores info as key/value pairs, using `{ }`
```python
person = {"name": "Prany", "city": "Toronto"}
person["name"]  # → "Prany"
```

**for loop** — repeats code for each item in a list
```python
for fruit in fruits:
    print(fruit)  # prints apple, then banana, then cherry
```

**enumerate()** — gives you a counter while looping
```python
for i, fruit in enumerate(fruits, 1):
    print(i, fruit)  # prints: 1 apple, 2 banana, 3 cherry
```

**import** — brings in an outside library
```python
from ddgs import DDGS  # grab the DDGS tool from the ddgs library
```
