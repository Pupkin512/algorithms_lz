import random
list=[] #создаём список
b=0
for i in range(100): #заполняем список 100 элементами
  list.append(random.randint(0,1000000))
list1=list
print('Исходный список: ', list)
#Сортировка пузырьком
print('///////////////Сортировка пузырьком/////////////////')
for i in range(99): #выполняем сортировку пузырьком
  for a in range (99-i):
    b+=1
    if list[a] < list[a+1]:
      list[a], list[a+1] = list[a+1], list[a]
  print('Список: ', list)
print('Новый список: ', list) #выводим список и количество сравнений
print('Количество сравнений:', b)
#Сортировка выбором
b=0
list=list1
print('/////////////////Сортировка выбором///////////////////')
for i in range(99): #выполняем сортировку выбором
  c = i
  for a in range(i + 1, 100):
     b+=1
     if list[a] > list[c]:
      c = a
  list[i], list[c] = list[c], list[i]
  print('Список: ', list)
print('Новый список: ', list) #выводим список и количество сравнений
print('Количество сравнений:', b)