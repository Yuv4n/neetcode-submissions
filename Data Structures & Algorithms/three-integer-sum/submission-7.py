class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sortednums = sorted(nums)
        results = []
        n = len(nums)

        for i in range(n - 2):
            
            #   Only negative first elements
            if sortednums[i] > 0:
                break
            #   Already been the first element    
            if i > 0 and sortednums[i] == sortednums[i-1]:
                continue
            
            left = i + 1
            right = n - 1

            while left < right:
                
                total = sortednums[i] + sortednums[left] + sortednums[right]

                if total > 0:
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    results.append([sortednums[i], sortednums[left], sortednums[right]])
                    left += 1
                    right -= 1
                    while left < right and sortednums[left-1] == sortednums[left]:
                        left += 1

        return results