from .models import Person

people = Person.objects.in_bulk()
for id in people:
    print(people[id].name)
    print(people[id].age)

# получаем объекты с id=1 и id=3
people2 = Person.objects.in_bulk([1, 3])
for id in people2:
    print(people2[id].name)
    print(people2[id].age)