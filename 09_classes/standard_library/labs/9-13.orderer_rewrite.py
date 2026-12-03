from collections import OrderedDict

glossary = OrderedDict()

glossary["variable"] = "A named storage location in memory for holding data."
glossary["string"] = "A series of characters enclosed in quotes."
glossary["list"] = "A collection of items in a particular order."
glossary["loop"] = "A structure used to repeat a block of code multiple times."
glossary["dictionary"] = "A collection of key-value pairs."
glossary["boolean"] = "A data type that has one of two possible values: True or False."
glossary["tuple"] = "An immutable, ordered collection of items."
glossary["method"] = "An action that Python can perform on a piece of data."
glossary["slice"] = "A specific group of items from a list or string."
glossary["function"] = "A named block of code designed to perform a specific task."

for word, definition in glossary.items():
    print(f"\n{word.title()}:")
    print(f"    {definition}")
