class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        count=0
        prefix_sum=0
        hashmap={0:1}

        for num in nums:
            prefix_sum+=num


            required = prefix_sum-k

            if required in hashmap:
                count+= hashmap[required]

            hashmap[prefix_sum]=hashmap.get(prefix_sum,0)+1

        return count
       

        