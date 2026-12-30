# 定义 show_config(**kwargs)，输出传入的所有训练参数。至少传入 model、learning_rate、batch_size、epochs。
# 提示
# 使用 kwargs.items() 遍历字典。
# 验收标准
# 能够正确输出四项配置。
def show_config(**kwargs):
    for key,value in kwargs.items():

        if key == "model":
            print("model:",value)
        elif key == "learning_rate":
            print("learning_rate:",value)
        elif key == "batch_size":
            print("batch_size:",value)
        elif key == "epochs":
            print("epochs:",value)
        else :
            print("不存在",key)


show_config(model="Qwen",learning_rate = 1,batch_size = 1,epochs = 1)    