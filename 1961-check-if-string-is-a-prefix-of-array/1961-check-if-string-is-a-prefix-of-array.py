class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        n = len(s)
        result = ""
        i = 0
        while i < len(words) and len(result) < n:
            result += words[i]
            i += 1
            if result == s:
                return True
        return False