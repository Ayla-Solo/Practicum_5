day1 =int(input())
day2 =int(input())
day3 =int(input())
oll=set()
oll.add(day1)
oll.add(day2)
oll.add(day3)
if len(oll)==1:
    print(3)
elif len(oll)==2:
    print(2)
elif len(oll)==3:
    print(1)
