
languge = 'Python'

if languge == 'Python':
    print('Верно Python')
else:
    print('Неверно')

age = 20

print(languge == 'Python' and not age < 18)

if age < 18:
    print('Доступ Заперщен')
elif age > 18 and age < 99:
    print('Проходит:')
elif age >= 99:
    print('Вам очень много лет')
else:
    print('Вам ровно 18 лет')
