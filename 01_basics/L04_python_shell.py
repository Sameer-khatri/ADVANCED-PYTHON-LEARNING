'''
1. WHAT IS PYTHON SHELL?

Python Shell is an interactive environment where we can execute
Python code directly and get immediate results without creating
a .py file.

It is basically used to quickly test small pieces of code,
debug and experiment with Python syntax and features.

It is also known as REPL (Read, Evaluate, Print, Loop).
'''


'''
2. HOW TO OPEN AND EXIT PYTHON SHELL

Type in terminal:

python       -> Windows
python3      -> Mac/Linux

>>> indicates that Python is ready to accept input.
... indicates that Python expects more input.

Example:

>>> 2 + 3
5

>>> "chai" * 3
'chaichaichai'

>>> x = 10
>>> x + 5
15

We don't need to use print() to see expression results in shell.

SHORTCUTS:

Ctrl + Z + Enter  -> Exit shell (Windows)
Ctrl + D          -> Exit shell (Mac/Linux)
Ctrl + C          -> Interrupt current execution
exit()            -> Exit shell
Up Arrow          -> Previous command
Down Arrow        -> Next command
'''


'''
3. USING MODULES IN PYTHON SHELL

>>> import os
>>> os.getcwd()

Returns the current working directory.

>>> os.listdir()

Returns the list of files and folders in the current directory.

>>> import sys
>>> sys.platform

Returns the operating system platform.

'win32'  -> Windows
'darwin' -> macOS
'linux'  -> Linux

>>> sys.executable

Returns the path of the current Python interpreter.

>>> dir(sys)

Shows available attributes and methods of the sys module.
'''


'''
4. IMPORTING OUR OWN MODULE

Suppose we have a file named hello_chai.py containing:

print("chai aur python")

def chai(n):
    print(n)

chai("lemon tea")


Now inside Python Shell, from the same directory:

>>> import hello_chai
chai aur python
lemon tea

>>> hello_chai.chai("mint tea")
mint tea

We can access functions and variables of an imported module
using the dot (.) operator.
'''


'''
5. RELOADING A MODULE (IMPORTANT)

When we import a module, Python stores it in memory
using a cache called sys.modules.

If we make changes to the original file after importing it,
Python does not automatically reflect those changes
in the current shell session.

For example, we add a new variable in hello_chai.py and save:

chai_one = "Masala Chai"

Now inside the existing Python Shell:

>>> hello_chai.chai_one

AttributeError: module 'hello_chai' has no attribute 'chai_one'

This happens because Python is still using the previously
loaded version of the module.

Even importing the module again normally won't update it.

SOLUTION:

>>> from importlib import reload
>>> reload(hello_chai)

Python re-executes the module and loads the updated code.

>>> hello_chai.chai_one
'Masala Chai'

Alternatively, we can exit the Python Shell, restart it
and import the module again.
'''


'''
6. COMMON ERRORS IN PYTHON SHELL

NameError:
When we use a variable or name that is not defined.

>>> print(sameer)


AttributeError:
When we try to access an attribute or function that
does not exist in an object or module.

>>> hello_chai.unknown_variable


IndentationError:
When indentation or spacing is incorrect.


SyntaxError:
When we violate Python syntax rules.


ModuleNotFoundError:
When Python cannot find the module we are importing.


Always read the last line of the error message first.
'''


'''
7. TERMINAL VS PYTHON SHELL

Normal Terminal (PowerShell):

python
python starting.py
pip install pyjokes
cd 01_basics
git status

Python Shell (>>>):

print("Hello")
import pyjokes
pyjokes.get_joke()
import os
os.getcwd()
exit()

Terminal is used to execute system commands.
Python Shell is used to execute Python statements interactively.
'''