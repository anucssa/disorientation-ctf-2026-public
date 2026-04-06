res = []
for i in range(23):
    for j in range(23):
        if (i * j) % 23 == 1:
            res.append(j)
            break
print(res)