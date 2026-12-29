# The predicted output: result = [4, 16]

values = [2, 5, 8, 11]
result = []

for value in values:
    if value%2 == 0:
        result.append(value*2)
print(result)