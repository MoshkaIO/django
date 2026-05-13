from .models import Person

people = Person.objects.all()

print(people)