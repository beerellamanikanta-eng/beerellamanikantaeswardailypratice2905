class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)
        nse = [n] * n
        pse = [-1] * n
        stack = []

        for i in range(n):
            while stack and nums[stack[-1]] > nums[i]:
                stack.pop()
            if stack:
                pse[i] = stack[-1]
            stack.append(i)
        stack = []

        for i in range(n - 1, -1, -1):
            while stack and nums[stack[-1]] >= nums[i]:
                stack.pop()

            if stack:
                nse[i] = stack[-1]

            stack.append(i)

        min_sum = 0

        for i in range(n):
            left = i - pse[i]
            right = nse[i] - i
            min_sum += nums[i] * left * right
        nge = [n] * n
        pge = [-1] * n
        stack = []
        for i in range(n):
            while stack and nums[stack[-1]] < nums[i]:
                stack.pop()

            if stack:
                pge[i] = stack[-1]

            stack.append(i)

        stack = []

        for i in range(n - 1, -1, -1):
            while stack and nums[stack[-1]] <= nums[i]:
                stack.pop()

            if stack:
                nge[i] = stack[-1]

            stack.append(i)

        max_sum = 0

        for i in range(n):
            left = i - pge[i]
            right = nge[i] - i
            max_sum += nums[i] * left * right

        return max_sum - min_sum
       
