from pydantic import BaseModel

class student(BaseModel):
    name : str = 'Aman'

new = student(
    name = 'Priyanshu')

print(new)