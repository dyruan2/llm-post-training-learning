# 编写一个装饰器 log_execution，在函数执行前打印“开始执行”，执行后打印“执行完成”。要求支持任意位置参数和关键字参数，并正确返回原函数结果。
# 提示
# 使用 wrapper(*args, **kwargs)，返回 func 的执行结果。
# 验收标准
# 装饰一个两个参数的加法函数，确认返回值正确。
from functools import wraps

def log_execution(func):

    @wraps(func)
    def wrapper(*args,**kwargs):

        print("开始执行")

        result=func(*args,**kwargs)

        print("执行完成")

        return result

    return wrapper

@log_execution
def add(a,b):
    return a+b


result=add(1,2)
print("结果是",result)