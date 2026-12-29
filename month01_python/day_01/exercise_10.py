records =   [
 {'text':'hello','score':0.9},
 {'text':'bad','score':0.2}, 
 {'text':'good','score':0.8}, 
 {'text':'poor','score':0.4}
            ]
sum = 0.0
for i in range(len(records)):
    for key,value in records[i].items():
        if key == "score" :
            sum += value
            if value >= 0.7 :
                print(records[i]["text"])

average = sum /len(records)
print(average)