from .models import Person


tom = Person.objects.create(name="Tom", age=23)

print(tom.id)
print(tom.name)
print(tom.age)

# получаем все объекты
# import asyncio
#
#
# async def acreate_person():
#     person = await Person.objects.acreate(name="Tim", age=26)
#     print(person.name)
#
#
# # запускаем асинхронную функцию acreate_person
# asyncio.run(acreate_person())


