def generate_pop_sequences(n):
    """
    生成所有可能的出栈序列

    参数:
        n: 元素数量，元素编号为 1, 2, 3, ..., n

    返回:
        所有可能的出栈序列列表
    """

    def backtrack(stack, pushed, popped, result):
        """
        回溯法生成所有可能的出栈序列
        """
        # 如果所有元素都已出栈，保存当前序列
        if len(popped) == n:
            result.append(popped[:])
            return

        # 选择1: 如果栈不为空，可以弹出栈顶元素
        if stack:
            # 弹出栈顶元素
            element = stack.pop()
            popped.append(element)

            # 递归处理
            backtrack(stack, pushed, popped, result)

            # 回溯，恢复状态
            popped.pop()
            stack.append(element)

        # 选择2: 如果还有元素未入栈，可以入栈下一个元素
        if pushed < n:
            # 入栈下一个元素
            stack.append(pushed + 1)

            # 递归处理
            backtrack(stack, pushed + 1, popped, result)

            # 回溯，恢复状态
            stack.pop()

    result = []
    backtrack([], 0, [], result)
    return result


def catalan_number(n):
    """
    计算第n个卡特兰数
    """
    from math import factorial
    return factorial(2 * n) // (factorial(n + 1) * factorial(n))


# 主程序
if __name__ == "__main__":
    n = int(input("请输入元素数量 n: "))

    # 生成所有出栈序列
    sequences = generate_pop_sequences(n)

    # 输出结果
    print(f"共有 {len(sequences)} 种可能的出栈序列:")
    for i, seq in enumerate(sequences, 1):
        print(f"{i}. {seq}")

    # 验证卡特兰数
    catalan = catalan_number(n)
    print(f"\n卡特兰数 C({n}) = {catalan}")