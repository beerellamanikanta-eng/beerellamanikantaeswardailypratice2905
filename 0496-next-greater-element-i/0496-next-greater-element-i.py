
class Solution:
    def nextGreaterElement(self, nums1, nums2):
        stack = []
        mp = {}

        for num in nums2:
            while stack and stack[-1] < num:
                mp[stack.pop()] = num
            stack.append(num)

        result = []

        for num in nums1:
            if num in mp:
                result.append(mp[num])
            else:
                result.append(-1)

        return result
