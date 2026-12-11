class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        total=sum(nums)
        left=0

        for i in range(len(nums)):
            # Total sum = left sum + right sum +current element
            right=total-left-nums[i]

            if left==right:
                return i 

            left += nums[i]

        return  -1
        
        