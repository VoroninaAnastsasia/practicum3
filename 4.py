x, y, n= map(int,input().split())
s = (x*100 + y) * n
rub = s//100
kop = s%100
print(rub,'руб.',kop,'коп.')
