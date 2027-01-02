class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        nums = []
        s = s.lower()

        for ch in s:
            if ch >= 'a' and ch <= 'z':
                continue
            else:
                nums.append(int(ch))

        if len(set(nums)) < 2:
            return -1

        ma = max(nums)
        sm = -1

        for n in nums:
            if n > sm and n != ma:
                sm = n

        return sm