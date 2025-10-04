import sys

def add_numbers(*args):
    """计算所有输入参数的和
    
    Args:
        *args: 任意数量的数值参数
        
    Returns:
        float: 所有参数的和
    """
    total = 0
    for num in args:
        total += num
    return total

def main():
    """处理命令行参数并执行加法计算"""
    if len(sys.argv) < 3:
        print("用法: python addition_calculator.py 数字1 数字2 [数字3 ...]")
        print("示例: python addition_calculator.py 1 2 3")
        sys.exit(1)
    
    try:
        numbers = [float(arg) for arg in sys.argv[1:]]
        result = add_numbers(*numbers)
        print(f"计算结果: {' + '.join(map(str, numbers))} = {result}")
    except ValueError as e:
        print(f"错误: 请输入有效的数字。详细信息: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()    