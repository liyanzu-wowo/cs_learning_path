class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        a=[]
        k = {')':'(','}':'{',']':'['}
        for i in s:
            if i in k.values():
                a.append(i)
            elif i in k.keys():
                if not a or a[-1] != k[i]:
                    return False
                else:
                    a.pop()
        if len(a) == 0:
            return True
        else:
            return False
        
