data = [int(l.strip()) for l in open('input.txt')]

count = {}
for n in data:
    if n in count:
        count[n] += 1
    else:
        count[n] = 1

top = sorted(count, key=count.get, reverse=True)
print(top[0] * top[1] * top[2])

top = sorted(count, key=count.get)
print(top[0] * top[1] * top[2])