class Solution(object):
    def simulateArray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        step = 0
        #updated = nums.copy()
        n = len(nums)
        if k == 0:
            return nums
        while step!=k :
            updated = nums[:]
            for i in range (0,n):

                if i > 0 and nums[i]>nums[i-1]:
                    updated[i]+=1
                
                if i<n-1 and nums[i]<=nums[i+1]:
                    updated[i]-=1
                
            step = step +1
            nums = updated
        
        return nums