class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        #以第一个字符串作为基准
        first = strs[0]
        for i in range(len(first)):
            a = first[i]
            for j in strs[1:]:
                if i >= len(j) or j[i] != a:
                    return first[:i]
        return first
    


           