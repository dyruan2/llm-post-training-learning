# 题目要求
# 给定 scores = [0.3, 0.8, 0.9, 0.4, 0.95]，使用 filter 和 lambda 筛选大于等于 0.7 的分数。
# 提示
# filter(function, iterable)，最后使用 list()。
# 验收标准
# 结果为 [0.8, 0.9, 0.95]。

scores = [0.3, 0.8, 0.9, 0.4, 0.95]

score1=list(filter(lambda x :x>=0.7,scores))
print(score1)