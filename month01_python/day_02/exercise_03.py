# 定义 calculate_average(*args)，可以接收任意数量的数字并返回平均值。
# 提示
# 先判断参数数量是否为零。
# 验收标准
# calculate_average(80, 90, 100) 应返回 90。
def calculate_average(*args):
    if len(args) == 0:
        print("参数为0")
    else :
        total = 0
        for x in args:
            total += x
        return total/len(args)


print(calculate_average(80, 90, 100))
    