import random
list = []
spisok = []
b=0
while len(list)<100: #заполняем список 100 элементами без повторов
    a= random.randint(0,1000000)
    if a not in list : 
        list.append(a)
spisok=sorted(list)
print(spisok)
n=int(input('Введите искомое число: ')) #запрашиваем ввод числа
for i in range(len(spisok)): #выполняем линейный поиск
    if n == spisok[i]:
        print('Количество сравнений в линейном поиске: ',i)
        print('Индекс искомого элемента: ', i)
        
low = 0
high = len(spisok) - 1
mid = len(spisok) // 2
while spisok[mid] != n and low <= high: #выполняем бинарный поиск
    if n > spisok[mid]:
        low = mid + 1
    else:
        high = mid - 1
    b += 1
    mid = (low + high) // 2

if low > high:
    print('Введенного элемента в списке нет')
else:
    print('Количество сравнений в бинарном поиске: ', b)   