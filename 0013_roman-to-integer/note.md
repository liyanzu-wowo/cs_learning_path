#0013

题目：[罗马数字转整数](https://leetcode.cn/problems/roman-to-integer/)

难度：简单

思路：
    准备一个字典：遍历每个罗马字符
    result = 0
    for循环：
        如果左边小于右边：
            利用右边减去左边
        否则：
            左边加右边

复杂度：
    时间：O(len(s))
    空间：O(1)