class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = set() 
        hm = defaultdict(int)
        for i in range(len(nums)):
            hm[nums[i]] = i

        for i in range(len(nums)):
            for j in range(len(nums)):
                if (i != j):
                    two_sum = nums[i] + nums[j]
                    compl = 0 - two_sum 
                    if (compl in hm.keys() and hm[compl] != i and 
                    hm[compl] != j and 
                    tuple(sorted([nums[i], nums[j], compl])) not in triplets):
                        triplets.add(tuple(sorted([nums[i], nums[j], compl])))

        return list(triplets)
                        