import math
a = int(input())
b = int(input())
c = int(input())
tr1 = math.degrees(math.acos((b**2 + c**2 - a**2)/(2*b*c)))
tr2 = math.degrees(math.acos((a**2 + c**2 - b**2)/(2*a*c)))
tr3 = 180 - tr1 - tr2
print(tr1, tr2, tr3)
