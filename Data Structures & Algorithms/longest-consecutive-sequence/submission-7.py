class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # sortnums = sorted(list(set(nums)))
        # maxstr = 0
        # if sortnums:
        #     maxstr = 1
        #     currstr = 1
        #     n = len(sortnums) - 1
        #     for i in range(n):
        #         if sortnums[i] + 1 == sortnums[i+1]:
        #             currstr += 1
        #         else:
        #             if maxstr < currstr:
        #                 maxstr = currstr
        #             currstr = 1
        #     if maxstr < currstr:
        #                 maxstr = currstr
        # return maxstr

        setnums = set(nums)
        maxstr = 0
        currstr = 0
        if setnums:
            for n in setnums:
                if n-1 not in setnums:
                    while n in setnums:
                        currstr += 1
                        n += 1
                    if maxstr < currstr:
                        maxstr = currstr
                    currstr = 0
        return maxstr
