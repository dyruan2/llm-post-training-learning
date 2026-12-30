# 题目要求
# 定义 filter_records(records, threshold=0.7)，返回所有 score 大于等于 threshold 的字典记录。要求支持自定义阈值，并且不能修改原始列表。
# 提示
# 创建新列表，在循环中 append。
# 验收标准
# 分别使用阈值 0.7 和 0.9 测试。

def filter_records(records,threshold=0.7):
    k = []
    for record in records:
        if record["score"] >= threshold :
            k.append(record)
    return k

records = [
    {"name":"a","score":1},
    {"name":"b","score":0.9},
    {"name":"b","score":0.5}
]
print(filter_records(records))
print(filter_records(records,0.4))