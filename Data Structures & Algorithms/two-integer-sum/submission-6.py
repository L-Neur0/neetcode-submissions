class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        compl = 0 
        hash_map = {val: idx for idx, val in enumerate(nums)}

        for i in range(len(nums)):
            compl = target - nums[i]
            if compl in hash_map.keys() and hash_map[compl] != i:
                return [i, hash_map[compl]]