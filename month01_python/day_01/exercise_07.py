text = 'post training for llm'
k = dict()

for i in text:
    if i != " ":
        k[i] = k.get(i,0)+ 1

print(k)