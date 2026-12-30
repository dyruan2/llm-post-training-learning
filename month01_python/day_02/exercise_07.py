# 给定三个模型及其 reward 分数，使用 sorted 按 reward 从高到低排序。
# 提示
# key=lambda model: model['reward']，reverse=True。
# 验收标准
# 排序结果从最高奖励到最低奖励。

model_reward=[
    {'model':'qwen','reward': 0.1},
    {'model':'deepseek','reward': 0.2},
    {'model':'GPT','reward': 0.9}
]
result = sorted(model_reward,key=lambda model:model["reward"],reverse = True)
print(result)