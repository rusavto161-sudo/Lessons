is_summer = True
is_weekend = True
#if is_summer == is_weekend:
if is_summer and is_weekend:
    print('Идеальный день для прогулки!')
elif is_weekend:
    print('выходной')
elif is_summer:
    print('рабочий день')
else:
    print('Сиди дома')
