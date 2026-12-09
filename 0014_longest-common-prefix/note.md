#0014

##题目：[最长公共前缀](https://leetcode.cn/problems/longest-common-prefix/)

编写一个函数来查找字符串数组中的最长公共前缀。

如果不存在公共前缀，返回空字符串 ""。

 

示例 1：

输入：strs = ["flower","flow","flight"]
输出："fl"
示例 2：

输入：strs = ["dog","racecar","car"]
输出：""
解释：输入不存在公共前缀。
 

提示：

1 <= strs.length <= 200
0 <= strs[i].length <= 200
strs[i] 如果非空，则仅由小写英文字母组成



难度：简单

思路：
    首先以第一个字符串为基准，防止溢出
    进行循环：
        将第一个字符串的该字母取出
        在剩下的几个字符串循环：
            if 第一个字符串的长度大于当前字符串 or 当前比对的字符不相等
                返回前i个

复杂度：
    时间：O(n*m)
    空间：O(n)
