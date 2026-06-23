from typing import TypedDict

class Person(TypedDict):
    Name : str
    Age : int

new : Person = {
    'Name' : 'Priyanshu',
    'Age' : 20
}

new2 : Person = {
    'Name' : 'Adit',
    'Age' : 45
}

print(new)
print('\n')
print(new2)