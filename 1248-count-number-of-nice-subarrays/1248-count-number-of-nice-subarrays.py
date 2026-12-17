
class Solution(object):
    def numberOfSubarrays(self, nums, k):

        def atMost(nums, k):
            if k < 0:
                return 0

            l = 0
            r = 0
            count = 0
            odd = 0
            n = len(nums)
            while r < n:
                if nums[r] % 2 != 0:
                    odd += 1
                while odd > k:
                    if nums[l] % 2 != 0:
                        odd -= 1
                    l += 1
                count += r - l + 1
                r += 1
            return count
        return atMost(nums, k) - atMost(nums, k - 1)
