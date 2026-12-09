class Solution(object):
    def fourSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[List[int]]
        """

        nums.sort()
        result = []

        for i in range(len(nums)):

            # Skip duplicate first numbers
            if i > 0 and nums[i] == nums[i-1]:
                continue

            for j in range(i+1, len(nums)):

                # Skip duplicate second numbers
                if j > i+1 and nums[j] == nums[j-1]:
                    continue

                left = j + 1
                right = len(nums) - 1

                while left < right:

                    total = nums[i] + nums[j] + nums[left] + nums[right]

                    if total == target:
                        result.append([nums[i], nums[j], nums[left], nums[right]])

                        left += 1
                        right -= 1

                        # Skip duplicate left numbers
                        while left < right and nums[left] == nums[left-1]:
                            left += 1

                        # Skip duplicate right numbers
                        while left < right and nums[right] == nums[right+1]:
                            right -= 1

                    elif total < target:
                        left += 1

                    else:
                        right -= 1

        return result