'''after importing function from another file,pycache file is creted in same directory where the file is present
-------------------NOW FIRST TALK HOW PYTHON WORKS-------------------
WHEN WE RUN A PYTHON FILE, PYTHON INTERPRETER covert file to bytecode,mostly hidden.
bytecode is basically not machine code but it is python specific interpretaion of source code.
bytecode is mainly fast as compared to source code and it is platform independent,which means it can run on any platform.
.pyc is basically compiled code only and also called frozen binaries.
folder is created during execution:----->>> --pychache--->>> is created when we run a python file and it contains .pyc files.
during pyc files creation,and mainly it checks for source code changes nad vesrion of file during creation,it only pushes changes if source code is changed,otherwise it will not create new pyc file.
it only works for imported files,not for main file,if there is no import or export then pycache folder will not be created.
then virtual machine[PVM;PYTHON VIRTUAL MACHINE]--also know as python interpreter, fetches the bytecode and executes it.'''

