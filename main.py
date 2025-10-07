from fastapi import FastAPI, HTTPException
from models import Person, PersonCreate
from tree import add_person, get_person, get_all_people

app = FastAPI(title="Family Tree API")

@app.post("/people")
def create_person(person: PersonCreate):
    if get_person(person.name):
        raise HTTPException(status_code=400, detail="Person already exists")
    add_person(person)
    return {"message": "Person added successfully"}

@app.get("/people/{name}", response_model=PersonCreate)
def read_person(name: str):
    person = get_person(name)
    if not person:
        raise HTTPException(status_code=404, detail="Person not found")
    return person

@app.get("/people", response_model=list[PersonCreate])
def list_people():
    return get_all_people()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Family Tree API"}