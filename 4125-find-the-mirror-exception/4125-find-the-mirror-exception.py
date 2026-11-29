def reverse(n):
    rev = 0
    while n!=0:
        dig = n%10
        rev = rev*10+dig
        n = n//10
    return rev
class Solution(object):
    def findMirrorException(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        for num in nums:
            rev = reverse(num)
            if rev in nums:
                continue
            return num
        return -1