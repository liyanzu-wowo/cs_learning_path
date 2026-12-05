class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        if x<0:
            return False
        else:
            b = str(x)
            a = b[::-1]
            if b == a:
                return True
            else:
                return False
