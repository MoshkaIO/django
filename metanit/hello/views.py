from .models import Person

from .models import Person

people = Person.objects.all()[:5]


print(people)