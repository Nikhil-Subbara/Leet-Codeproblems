class Solution(object):
    def alternateDigitSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        s = str(n)
        ans = 0
        for i in range (0,len(s)):
            if i%2==0:
                ans = ans + int(s[i])
            else:
                ans = ans - int(s[i])
        return ans