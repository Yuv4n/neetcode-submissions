class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        numsdic = {}
        solutions = []
        solutionsset = []
        n = len(nums)

        for i in range(n):
            numsdic[nums[i]] = i
        
        for i in range(n):
            for j in range(n):
                if i != j:
                    other = -(nums[i] + nums[j])
                    if other in numsdic:
                        if numsdic[other] != i and numsdic[other] != j:
                            if {nums[i], nums[j], other} not in solutionsset:
                                solutions.append([nums[i], nums[j], other])
                                solutionsset.append({nums[i], nums[j], other})
        return solutions