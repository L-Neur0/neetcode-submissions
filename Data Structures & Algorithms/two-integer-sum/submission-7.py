class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}

        for i in range(len(nums)):
            compl = target - nums[i]
            if compl in hash_map:
                return [hash_map[compl], i]
            hash_map[nums[i]] = i