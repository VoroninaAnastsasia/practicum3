N = int(input())
C = int(input())
Z = int(input())
page = (Z - 1) // (N*C) + 1
col = ((Z-1)//N) % C + 1
row =  (Z - 1) % N + 1
print('страница', page , 'столбец', col, 'строка', row)

