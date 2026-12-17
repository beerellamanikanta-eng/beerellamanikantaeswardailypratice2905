
class Solution(object):
    def numSubarraysWithSum(self, nums, goal):

        def atMost(nums, goal):
            if goal < 0:
                return 0

            l = 0
            r = 0
            count = 0
            s = 0
            n = len(nums)

            while r < n:
                s += nums[r]

                while s > goal:
                    s -= nums[l]
                    l += 1

                count += r - l + 1
                r += 1

            return count

        return atMost(nums, goal) - atMost(nums, goal - 1)
