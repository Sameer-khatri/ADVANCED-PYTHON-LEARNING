'''
            PYTHON DATA TYPES / OBJECT TYPES
            --------------------------------

Everything in Python is an object.
Every object has a type, value and identity.

Python is dynamically typed, meaning we don't need
to explicitly declare the datatype of a variable.
'''


# 01. NUMBERS ----------------------------------------

a = 1234            # Integer (int)
b = 3.1415          # Float (float)
c = 3 + 4j          # Complex (complex)
d = 0b111           # Binary representation of integer (7)

from decimal import Decimal
from fractions import Fraction

e = Decimal("3.14")  # Precise decimal arithmetic
f = Fraction(1, 3)   # Fractional numbers

# Numbers are IMMUTABLE.


# 02. STRINGS ----------------------------------------

a = 'spam'
b = "Bob's"
c = b'a\x01c'       # Bytes object (binary data)
d = u'sp\xc4m'      # Unicode string

# Strings are ordered and IMMUTABLE.
# Strings have several built-in methods.


# 03. LIST -------------------------------------------

a = [1, 2, 3, 4]
b = [1, [2, 'three'], 4.5]   # Nested list
c = list(range(10))           # Numbers from 0 to 9

# Just like JavaScript arrays, Python lists can
# store different datatypes together.

data = [
    10,             # Integer
    "Sameer",       # String
    True,           # Boolean
    3.14,           # Float
    [1, 2, 3],      # List
    {"age": 20},    # Dictionary
    (4, 5),         # Tuple
    {6, 7}          # Set
]

# Ordered
# MUTABLE
# Allows duplicate values
# Supports indexing and slicing
# Methods --> append(), remove(), pop(), etc.


# 04. TUPLE ------------------------------------------

a = (1, 'spam', 4, 'U')
b = tuple('spam')   # ('s', 'p', 'a', 'm')
c = (1,)            # Single element tuple

# Ordered
# IMMUTABLE
# Allows duplicate values
# Supports indexing and slicing
# Methods --> count(), index()

# NOTE --> (1) is an integer, whereas (1,) is a tuple.


# 05. DICTIONARY -------------------------------------

a = {'food': 'spam', 'taste': 'yum'}
b = dict(hours=10)

student = {
    "name": "Sameer",
    "age": 20,
    "course": "CSE"
}

# Stores data in KEY-VALUE pairs.
# MUTABLE
# Maintains insertion order.
# Keys must be unique.
# Values can be duplicated.

# Access --> student["name"]


# 06. SET --------------------------------------------

a = set('abc')
b = {'a', 'b', 'c'}
c = {1, 2, 2, 3, 3}     # {1, 2, 3}

# Unordered
# MUTABLE
# Does not allow duplicate elements.
# Does not support indexing.

# IMPORTANT -->
# {}    --> Empty dictionary
# set() --> Empty set


# 07. FILE OBJECTS -----------------------------------

# Used to read and write files.

# open('eggs.txt')
# open(r'C:\ham.bin', 'wb')

# r  --> Read
# w  --> Write
# a  --> Append
# b  --> Binary mode


# 08. BOOLEAN ----------------------------------------

a = True
b = False

# Represents logical values.
# IMMUTABLE
# True and False start with capital letters.


# 09. NONE -------------------------------------------

a = None

# Represents the absence of a value.
# Datatype --> NoneType
# Somewhat similar to null in JavaScript.
# IMMUTABLE


# 10. OTHER OBJECT TYPES -----------------------------

# Functions
# Modules
# Classes


# 11. ADVANCED CONCEPTS ------------------------------

# Decorators
# Generators
# Iterators
# Metaprogramming


# 12. CHECKING DATATYPES -----------------------------

print(type(10))          # <class 'int'>
print(type(3.14))        # <class 'float'>
print(type("Sameer"))    # <class 'str'>
print(type([1, 2]))      # <class 'list'>
print(type((1, 2)))      # <class 'tuple'>
print(type({1, 2}))      # <class 'set'>
print(type({}))          # <class 'dict'>
print(type(True))        # <class 'bool'>
print(type(None))        # <class 'NoneType'>


'''
---------------- QUICK REVISION ----------------

DATATYPE        MUTABILITY      ORDERED

Integer         Immutable       -
Float           Immutable       -
Complex         Immutable       -
String          Immutable       Yes
List            Mutable         Yes
Tuple           Immutable       Yes
Dictionary      Mutable         Yes
Set             Mutable         No
Boolean         Immutable       -
NoneType        Immutable       -

------------------------------------------------

Mutable   --> Object can be modified after creation.
Immutable --> Object cannot be modified after creation.

Python treats all values as objects.

Unlike JavaScript, Python does not formally classify
its types into primitive and non-primitive categories.
'''