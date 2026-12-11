class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        s = ""
        res = ""
        maxs = ""
        i = 1
        count = 0

        while i <= len(strs[0]):
            s = strs[0][:i]
            count = 0

            for word in strs:
                if word.startswith(s):
                    count += 1

            if count == len(strs):
                res = s
                if len(res) > len(maxs):
                    maxs = res
            else:
                return maxs

            i += 1

        return maxs