# Looping Through a Dictionary in Python

## Overview

A single Python dictionary can contain just a few key-value pairs or millions of pairs. Because dictionaries can store large amounts of data, Python allows you to loop through them efficiently. Dictionaries can be used to store information in a variety of ways; therefore, several different ways exist to loop through them.

This guide covers:
- **Looping through key-value pairs** - accessing both keys and values simultaneously using `.items()`
- **Looping through keys** - iterating over dictionary keys using `.keys()` or default loop behavior
- **Sorting keys** - organizing keys in alphabetical order during iteration using `sorted()`
- **Looping through values** - extracting all values using `.values()` and eliminating duplicates with `set()`

---

## Table of Contents

1. [Looping Through All Key-Value Pairs](#looping-through-all-key-value-pairs)
2. [Looping Through All Keys](#looping-through-all-keys)
3. [Looping Through Keys in Order](#looping-through-keys-in-order)
4. [Looping Through All Values](#looping-through-all-values)
5. [Common Mistakes](#common-mistakes)
6. [Exercises](#exercises)
7. [Quick References](#quick-references)
8. [Related Topics](#related-topics)
9. [Additional Resources](#additional-resources)
10. [Key Takeaways](#key-takeaways)

---

## Looping Through All Key-Value Pairs

### The items() Method

When you need to work with both the key and its corresponding value, use the `.items()` method inside a `for` loop. This method returns a list-like view of key-value pairs, which are unpacked into two separate loop variables.

```python
user_0 = {
    'username': 'sourav',
    'first': 'sourov',
    'last': 'das',
}

for key, value in user_0.items():
    print(f"\nKey: {key}")
    print(f"Value: {value}")
```

**Output:**
```text
Key: username
Value: sourav

Key: first
Value: sourov

Key: last
Value: das
```

### Using Descriptive Variable Names

You can choose any names for the loop variables. Using descriptive names makes the code significantly easier to read when iterating over real-world data structures.

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
}

for name, language in favorite_languages.items():
    print(f"{name.title()}'s favorite language is {language.title()}.")
```

**Output:**
```text
Jen's favorite language is Python.
Sarah's favorite language is C.
Edward's favorite language is Ruby.
Phil's favorite language is Python.
```

---

## Looping Through All Keys

### The keys() Method

When you only need the keys from a dictionary, use the `.keys()` method.

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
}

for name in favorite_languages.keys():
    print(name.title())
```

**Output:**

```text
Jen
Sarah
Edward
Phil
```

**Note:** Looping through keys is the default behavior in Python. Writing `for name in favorite_languages:` gives the exact same result as `for name in favorite_languages.keys():`.

### Accessing Values Within a Key Loop

You can access the value associated with the current key inside the loop by using standard dictionary lookup syntax `dictionary[key]`.

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
}

friends = ['phil', 'sarah']

for name in favorite_languages.keys():
    print(name.title())
    if name in friends:
        print(f"  Hi {name.title()}, I see your favorite language is {favorite_languages[name].title()}!")
```

**Output:**
```text
Jen
Sarah
  Hi Sarah, I see your favorite language is C!
Edward
Phil
  Hi Phil, I see your favorite language is Python!
```

### Checking Key Membership

The `.keys()` method is also useful for checking whether a specific key exists in a dictionary using the `in` or `not in` operators.

```python
if 'erin' not in favorite_languages.keys():
    print("Erin, please take our poll!")
```

**Output:**
```text
Erin, please take our poll!
```

---

## Looping Through Keys in Order

### Sorting Keys with sorted()

Dictionaries preserve key connections, but you may want to present keys in a sorted order. Wrap the `sorted()` function around `dictionary.keys()` to iterate through keys alphabetically or numerically.

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
}

for name in sorted(favorite_languages.keys()):
    print(f"{name.title()}, thank you for taking the poll.")
```

**Output:**
```text
Edward, thank you for taking the poll.
Jen, thank you for taking the poll.
Phil, thank you for taking the poll.
Sarah, thank you for taking the poll.
```

---

## Looping Through All Values

### The values() Method

If you only care about the values stored in a dictionary, use the `.values()` method.

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
}

print("The following languages have been mentioned:")
for language in favorite_languages.values():
    print(language.title())
```

**Output:**
```text
The following languages have been mentioned:
Python
C
Ruby
Python
```

### Removing Duplicates with set()

To extract unique values without repetitions, wrap `set()` around `dictionary.values()`. A set is an unordered collection of unique elements.

```python
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
}

print("The following languages have been mentioned:")
for language in set(favorite_languages.values()):
    print(language.title())
```

**Output:**
```text
The following languages have been mentioned:
Python
C
Ruby
```

---

## Common Mistakes

* **Forgetting `.items()` when using two variables:** Writing `for key, value in user_0:` without `.items()` will crash your code with a `ValueError`. You must use `user_0.items()` whenever you want both the key and the value.
* **Forgetting the parentheses `()`:** `.items()`, `.keys()`, and `.values()` are methods, so they always need empty parentheses at the end. Leaving them off (like `user_0.items`) will cause a `TypeError`.
* **Expecting `.values()` to skip duplicates:** Calling `.values()` prints every value, even if the same one appears multiple times. Wrap it in `set()` (like `set(favorite_languages.values())`) if you only want unique values.
* **Using two variables with `.keys()` or `.values()`:** Those methods only give you one item at a time. Using `for k, v in my_dict.keys():` will cause an error—use just one variable.

---

## Exercises

File naming convention: Use descriptive, lowercase names with underscores (e.g., `glossary_2.py`)

### Exercise 6-4: Glossary 2

Now that you know how to loop through a dictionary, clean up the code from Exercise 6-3 by replacing your series of `print()` statements with a loop that runs through the dictionary's keys and values. When you're sure that your loop works, add five more Python terms to your glossary. When you run your program again, these new words and meanings should automatically be included in the output.

* **Solution:** [Exercise 6-4: Glossary 2](labs/6-03.glossary.py)

### Exercise 6-5: Rivers

Make a dictionary containing three major rivers and the country each river runs through (e.g., `'nile': 'egypt'`).

* Use a loop to print a sentence about each river, such as *"The Nile runs through Egypt."*
* Use a loop to print the name of each river included in the dictionary.
* Use a loop to print the name of each country included in the dictionary.

* **Solution:** [Exercise 6-5: Rivers](labs/6-05.rivers.py)

### Exercise 6-6: Polling

* Make a list of people who should take the favorite languages poll. Include some names that are already in the dictionary and some that are not.
* Loop through the list of people who should take the poll. If they have already taken the poll, print a message thanking them for responding. If they have not yet taken the poll, print a message inviting them to take the poll.

* **Solution:** [Exercise 6-6: Polling](labs/6-06.polling.py)

---

## Quick References

| Concept | Example Syntax | Description |
| --- | --- | --- |
| **Loop Pairs** | `for k, v in d.items():` | Iterates through key-value pairs simultaneously |
| **Loop Keys** | `for k in d.keys():` | Iterates through keys (default behavior) |
| **Sorted Loop** | `for k in sorted(d.keys()):` | Iterates through keys in alphabetical order |
| **Loop Values** | `for v in d.values():` | Iterates through values (includes duplicates) |
| **Unique Values** | `for v in set(d.values()):` | Iterates through unique values using a set |

---

## Related Topics

* [Working with dictionaries](../working_with_dictionaries/working_with_dictionaries.md)
* [Nesting](../nesting/nesting.md)
* [Introducing while loops](../../07_user_input_and_while_loops/introducing_while_loops/introducing_while_loops.md)

---

## Additional Resources

* [Python Official Documentation: Dictionaries](https://docs.python.org/3/tutorial/datastructures.html)
* [Real Python: Defining and Using Dictionaries](https://realpython.com/python-dicts/)

---

## Key Takeaways

* **Loop through both with `.items()`:** Use `for key, value in dictionary.items():` when you need both the key and its value, and pick clear variable names (like `name, language`) so your code reads easily.
* **Keys are the default:** Writing `for name in favorite_languages:` does the exact same thing as `for name in favorite_languages.keys():`—Python loops through keys automatically.
* **Sort keys with `sorted()`:** Wrap `sorted()` around `dictionary.keys()` whenever you want to loop through your dictionary in alphabetical or numerical order.
* **Get unique values with `set()`:** Use `.values()` when you only care about the values, and wrap it in `set()` to automatically remove any repeated items.

---

*Last Updated: December 13, 2026*
