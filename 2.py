time = int(input())
h = time//(60*60)
m = (time%3600)//60
s =  time%60
print(h,'часов',m,'минут',s,'секунд')
