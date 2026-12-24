class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        reverse=s.split()
        reverse = reverse[::-1]
        return " ".join(reverse)
        