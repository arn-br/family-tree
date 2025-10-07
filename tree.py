from models import Person, PersonCreate

family_tree: dict[str, PersonCreate] = {}

def add_person(person_data: PersonCreate):
    family_tree[person_data.name] = person_data

    for parent in [person_data.mom, person_data.dad]:
        if parent.name not in family_tree:
            family_tree[parent.name] = PersonCreate(
                name=parent.name,
                birth_date=parent.birth_date,
                mom=None,
                dad=None,
                children=[]
            )

    for child in person_data.children:
        if child.name not in family_tree:
            family_tree[child.name] = PersonCreate(
                name=child.name,
                birth_date=child.birth_date,
                mom=None,
                dad=None,
                children=[]
            )

def get_person(name: str) -> PersonCreate | None:
    return family_tree.get(name)

def get_all_people() -> list[PersonCreate]:
    return list(family_tree.values())