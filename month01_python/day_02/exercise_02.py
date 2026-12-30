# 题目要求
# 定义 analyze_scores(scores)，返回平均分、最高分和最低分。输入 [80, 90, 70, 100]。
# 提示
# 使用 sum、len、max、min，返回三个结果。
# 验收标准
# 平均分 85，最高分 100，最低分 70。



def analyze_scores(scores):
    if len(scores) == 0:
        raise ValueError("成绩列表不能为空")
    
    average = sum(scores)/len(scores)
    return average,max(scores),min(scores)

scores=[80, 90, 70, 100]
print(analyze_scores(scores))
