# 题目要求
# 定义 calculate_reward(score, weight)，返回 score × weight。分别测试 0.8、0.9、1.5 等输入。
def calculate_reward(score,weight):
    return score*weight

print(calculate_reward(0.8,2))
print(calculate_reward(0.9,2))
print(calculate_reward(1.5,2))