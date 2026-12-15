class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = float('-inf')
        cur_sum = 0

        for r in range(len(nums)):
            cur_sum += nums[r]
            if nums[r] > cur_sum:
                cur_sum = nums[r]
            max_sum = max(max_sum, cur_sum)
        return max_sum 
