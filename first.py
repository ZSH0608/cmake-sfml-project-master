def add_interactive():
    # 提示用户输入第一个数字
    num1 = input("请输入第一个数字：")
    # 提示用户输入第二个数字
    num2 = input("请输入第二个数字：")
    
    try:
        # 将输入的字符串转换为浮点数
        result = float(num1) + float(num2)
        print(f"计算结果：{num1} + {num2} = {result}")
    except ValueError:
        print("错误：请输入有效的数字（例如 3 或 5.6）")

# 运行函数
add_interactive()