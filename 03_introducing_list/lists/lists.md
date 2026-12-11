# Lists in Python

## Overview

A list is a collection of items in a particular order. You can include letters, digits, or names in a list. The items do not have to be related in any particular way. Because a list usually contains more than one element, it is best practice to make the name of your list plural (e.g., `letters`, `digits`, `countries`).

This guide covers:
- **What is a List?** - Definition, square bracket syntax, and raw representation
- **Accessing Elements** - Indexing and applying string methods directly to items
- **Zero-Based & Negative Indexing** - Understanding position mapping and end-relative access
- **Using Individual Values** - Injecting list elements into f-strings and variables
- **Avoiding Index Errors** - Troubleshooting `IndexError` and handling edge cases

---

## Table of Contents

1. [What is a List?](#what-is-a-list)
2. [Accessing Elements in a List](#accessing-elements-in-a-list)
3. [Index Positions Start at 0, Not 1](#index-positions-start-at-0-not-1)
4. [Using Individual Values from a List](#using-individual-values-from-a-list)
5. [Avoiding Index Errors](#avoiding-index-errors)
6. [Common Mistakes](#common-mistakes)
7. [Exercises](#exercises)
8. [Quick Reference](#quick-reference)
9. [Related Topics](#related-topics)
10. [Additional Resources](#additional-resources)

---

## What is a List?

Square brackets (`[]`) indicate a list, and individual elements are separated by commas.

```python
countries = ['india', 'sweden', 'canada', 'morocco']
print(countries)
```

**Output:**

```
['india', 'sweden', 'canada', 'morocco']
```

> **Note:** Printing a list directly returns its raw representation, including square brackets and quotes.

---

## Accessing Elements in a List

Lists are ordered collections. You access any element by providing its position or index inside square brackets. String methods (like `.title()`, `.upper()`, `.lower()`) can be applied directly to list elements.

```python
countries = ['india', 'sweden', 'canada', 'morocco']

# Accessing first item
print(countries[0])

# Applying string formatting
print(countries[0].title())
```

**Output:**

```
india
India
```

---

## Index Positions Start at 0, Not 1

Python considers the first item in a list to be at position `0`, not `1`.

* **Zero-Based Indexing:**
* First item: Index `0`
* Second item: Index `1`
* Nth item: Index `N - 1`


* **Negative Indexing:**
* Last item: Index `-1`
* Second item from end: Index `-2`
* Third item from end: Index `-3`



```python
countries = ['india', 'sweden', 'canada', 'morocco']

print(countries[1])
print(countries[3])
print(countries[-1])
```

**Output:**

```
sweden
morocco
morocco
```

---

## Using Individual Values from a List

Individual list items can be used just like any other variable (e.g., in string concatenation or f-strings).

```python
countries = ['india', 'sweden', 'canada', 'morocco']

# Building a message using list element
message = f"I want to visit {countries[0].title()}."
print(message)
```

**Output:**

```
I want to visit India.
```

---

## Avoiding Index Errors

An `IndexError` occurs when you request an index that does not exist in the list. This is often caused by off-by-one errors.

```python
countries = ['india', 'sweden', 'canada', 'morocco']
print(countries[4])
```

**Error Output:**

```
Traceback (most recent call last):
  File "countries.py", line 2, in <module>
    print(countries[4])
IndexError: list index out of range
```

### Key Edge Cases & Troubleshooting

* **Empty Lists:** Using index `-1` on an empty list (`[]`) causes an `IndexError`.
* **Debugging Tip:** Print the actual list or `len(list)` to verify its current size before accessing elements.

---

## Common Mistakes

### 1. Assuming Indexing Starts at 1 (Off-by-One Error)
New programmers often try to access the first element using index `1` or the last element using `len(list)`.

```python
countries = ['india', 'sweden', 'canada', 'morocco']

# Incorrect: Skips 'india' and points to 'sweden'
print(countries[1])

# Incorrect: Raises IndexError (valid indices are 0 to 3)
print(countries[4])

# Correct: Use 0 for the first item and -1 for the last item
print(countries[0])
print(countries[-1])
```

### 2. Using Parentheses `()` Instead of Square Brackets `[]`

Using parentheses when defining or indexing a list creates a `tuple` or triggers a `TypeError` because Python interprets parentheses after a variable name as a function call.

```python
countries = ['india', 'sweden', 'canada', 'morocco']

# Incorrect: TypeError: 'list' object is not callable
print(countries(0))

# Correct: Always use square brackets for indexing
print(countries[0])
```

### 3. Calling String Methods on the Entire List

String methods like `.title()` or `.upper()` work on individual string elements, not on the list object itself.

```python
countries = ['india', 'sweden', 'canada', 'morocco']

# Incorrect: AttributeError: 'list' object has no attribute 'title'
print(countries.title())

# Correct: Access a specific element first, then apply the method
print(countries[0].title())
```

### 4. Forgetting Quotes Around String Elements

Omitting quotation marks around text items causes Python to treat them as undefined variable names.

```python
# Incorrect: NameError: name 'india' is not defined
countries = [india, sweden]

# Correct: Wrap string elements in single or double quotes
countries = ['india', 'sweden']
```

---

## Exercises

File naming convention: Use descriptive, lowercase names with underscores (e.g., `names.py`).

### Exercise 3-1: Names

Store friends' names in a list `names`. Print each person's name by accessing each element individually.

* **Solution:** [Exercise 3-1: Names](labs/3.1_names.py)

### Exercise 3-2: Greetings

Send a personalized greeting message to each person using the `names` list.

* **Solution:** [Exercise 3-2: Greetings](labs/3.2_greetings.py)

### Exercise 3-3: Your Own List

Create a list of preferred modes of transportation and print statements about them.

* **Solution:** [Exercise 3-3: Your Own List](labs/3.3_your_own_list.py)

### Exercise 3-4: Intentional Error

Modify an index in a program to intentionally trigger an `IndexError`, then correct it.

* **Solution:** [Exercise 3-4: Intentional Error](labs/3.4_international_error.py)

---

## Quick Reference

| Concept | Syntax Example | Description |
| --- | --- | --- |
| **List Declaration** | `countries = ['a', 'b']` | Creates a list with elements |
| **First Element** | `countries[0]` | Accesses the 1st item |
| **Last Element** | `countries[-1]` | Accesses the last item safely |
| **String Method** | `countries[0].title()` | Applies string method to item |
| **String Formatting** | `f"{countries[0]}"` | Embeds element in f-string |

---

## Related Topics

* [Modifying Elements](../modifying_elements/modifying_elements.md)
* [Organizing Lists](../organizing_lists/organizing_lists.md)
* [Making Numerical Lists](../../04_working_with_lists/making_numerical_lists/making_numerical_lists.md)

---

## Additional Resources

* [Python Official Documentation: Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
* [Real Python: Lists in Python](https://realpython.com/python-lists-tuples/)
* **Python Crash Course by Eric Matthes**

---

*Last Updated: November 30 ,2026*
