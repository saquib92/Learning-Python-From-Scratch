'''
    Their are two types of modules
    - Built in Modules
    - External Modules
    - refer below link for python built - in modules doc
    - https://docs.python.org/3/py-modindex.html
    - we can create our own module i have created a module my_module.py
'''

# built in python module
import math
# our own created module
import my_module
import sys
import requests
# external modules import using pip install {name of the module} 
# for example pip install request

print(sys.executable)

print(math.sqrt(16))

my_module.hello()

r = requests.get("https://docs.python.org/3/py-modindex.html")
print(r.text)