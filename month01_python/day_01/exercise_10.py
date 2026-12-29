records =   [
 {'text':'hello','score':0.9},
 {'text':'bad','score':0.2}, 
 {'text':'good','score':0.8}, 
 {'text':'poor','score':0.4}
            ]
# sum = 0.0
# for i in range(len(records)):
#     for key,value in records[i].items():
#         if key == "score" :
#             if value >= 0.7 :
#                 sum += value
#                 print(records[i]["text"])

total = 0 
count = 0 
for record in records:
    if record["score"] >= 0.7 :
        count += 1
        print(record["text"])
        total += record["score"]

if count > 0:
    average = total/count
    print(average)
else:
    print("全部不合格")