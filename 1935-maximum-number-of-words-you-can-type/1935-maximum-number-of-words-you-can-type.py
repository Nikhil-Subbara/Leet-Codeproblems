class Solution(object):
    def canBeTypedWords(self, text, brokenLetters):
        """
        :type text: str
        :type brokenLetters: str
        :rtype: int
        """
        c = 0
        breaked = text.split()
        for word in breaked:
            for char in brokenLetters:
                if char in word:
                    break
            else:
                c = c+1
        return c