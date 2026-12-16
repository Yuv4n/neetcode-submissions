class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # total = 1
        # output = []
        # zero1, zero2 = False, False
        # for i in nums:
        #     if i:
        #         total *= i
        #     if not i and zero1:
        #         zero2 = True
        #     if not i:
        #         zero1 = True
        # if zero2:
        #     return [0] * len(nums)
        # for j in nums:
        #     if zero1:
        #         output.append(0 if j else total)
        #     else:
        #         output.append(total//j)
        # return output

        n = len(nums)
        output = [1] * n

        prefix = 1
        for i in range(n):
            output[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(n - 1, -1, -1):
            output[i] *= suffix
            suffix *= nums[i]

        return output