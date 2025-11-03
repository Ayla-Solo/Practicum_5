h1,h2,h3 = map(int, input().split())
a = []
a.append(h1)
a.append(h2)
a.append(h3)
amax = max(a)
a.remove(max(a))
print(amax, max(a), min(a))
