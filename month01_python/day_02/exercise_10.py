# 编写 timer 装饰器，记录函数执行时间。使用 time.time()，并使用 functools.wraps。装饰一个模拟训练函数 train_model(epochs)，让它循环执行指定轮数。
# 提示
# 记录开始时间和结束时间，保留原函数返回值。
# 验收标准
# train_model(3) 正常运行，并输出耗时及原函数名称。
from functools import wraps
import time

def timer(func):

    @wraps(func)
    def train(*args):
        start = time.time()
        func(*args)
        end = time.time()
        return f"耗时：{end - start}"
    return train

@timer
def train_model(epochs):
    for count in range(epochs):
        count += 1 
        print("train_model训练",count,"轮")

print(train_model(3))