a = [{"Black" : "F0000"}, {"White" : "FF000"}, {"Brown" : "FFF00"}, {"Brown" : "FFF00"}]

result = []

for i in a:
    if i not in result:
        result.append(i)

print(result)