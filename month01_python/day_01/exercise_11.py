# 1. 统计数据总量。
# 2. 统计合格数据数量（score >= 0.7）。
# 3. 计算合格率。
# 4. 计算合格数据平均分。
# 5. 输出所有不合格的数据。
# 数据总量：5
# 合格数量：3
# 合格率：60%
# 合格数据平均分：0.8833
# 不合格数据：B、D


records = [
    {"text": "A", "score": 0.9},
    {"text": "B", "score": 0.2},
    {"text": "C", "score": 0.8},
    {"text": "D", "score": 0.4},
    {"text": "E", "score": 0.95}
]

print("数据总量:",len(records))

total = 0
count = 0
a = []
for record in records:
    if record["score"] >= 0.7:
        count += 1
        total += record["score"]
    else:
        a.append(record["text"])

if len(records) == 0:
    print("数据为空")
else:
    print("合格数量:", count)
    print("合格率:", f"{count/len(records):.1%}")
    print("不合格数据:", a)

    if count > 0:
        print("合格数据平均分:", total/count)
    else:
        print("没有合格数据，无法计算平均分")