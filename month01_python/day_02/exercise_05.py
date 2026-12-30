# 题目要求
# 定义全局变量 total = 0，编写 add_score(score) 函数，通过参数和返回值更新累计分数。再编写一个不使用 global 的版本。
# 提示
# 可以让函数返回新的 total，再在外部重新赋值。
# 验收标准
# 依次加入 0.8 和 0.9，累计结果为 1.7。
#1
total = 0
def add_score(score):
    global total
    total += score

add_score(0.8)
add_score(0.9)
print(total)
#2
def add_score2():
    total = 0
    def add(score):
        nonlocal total
        total += score
        return total
    return add

total2 = add_score2()
print(total2(0.8))
print(total2(0.9))
