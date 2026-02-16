#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def fibonacci(n, memo=None):
    """
    使用记忆化递归计算斐波那契数列的第 n 项
    
    参数:
        n: 要计算的项数（从0开始）
        memo: 字典，用于存储已计算的结果（记忆化）
    
    返回:
        第 n 项的斐波那契数
    """
    # 初始化记忆化字典
    if memo is None:
        memo = {}
    
    # 基础情况：第0项和第1项
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    # 如果已经计算过，直接返回缓存的结果
    if n in memo:
        return memo[n]
    
    # 递归计算并存储结果
    memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)
    return memo[n]


if __name__ == "__main__":
    # 计算第 20 项
    n = 20
    result = fibonacci(n)
    print(f"斐波那契数列的第 {n} 项是: {result}")
    
    # 验证：打印前 21 项（从第0项到第20项）
    print("\n前 21 项斐波那契数列:")
    for i in range(21):
        print(f"F({i}) = {fibonacci(i)}")
