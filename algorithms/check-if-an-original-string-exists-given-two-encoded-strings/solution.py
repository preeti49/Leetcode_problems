class Solution(object):
    def subArrayRanges(self, nums):
        total = 0
        n = len(nums)
        for i in range(n):
            lo = hi = nums[i]
            for j in range(i + 1, n):
                if nums[j] < lo:
                    lo = nums[j]
                elif nums[j] > hi:
                    hi = nums[j]
                total += hi - lo
        return total