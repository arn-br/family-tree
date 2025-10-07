from pydantic import BaseModel

class Person(BaseModel):
    name: str
    birth_date: str

class PersonCreate(Person):
    name: str
    birth_date: str
    mom: Person
    dad: Person
    children: list[Person] = []