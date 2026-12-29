models = [
    {'name':'Qwen','params':7}, 
    {'name':'Llama','params':8}, 
    {'name':'DeepSeek','params':3}
         ]
# for i in range(len(models)):
#     for key,value in models[i].items():
#         print(key)
#         print(value) 
total = 0 
for model in models:
    print(model["name"],model["params"])
    total += model["params"]

print(total,"B")