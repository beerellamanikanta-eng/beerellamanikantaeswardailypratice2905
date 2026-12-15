class Solution(object):
    def longestOnes(self, nums, k):
        zerocount =0
        start =0
        max_ones =0
        n =len(nums)
        for right in range(n):
            if nums[right ]==0:
                zerocount+=1
            
            while zerocount>k:
                if nums[start]==0:
                    zerocount -=1
                start+=1
            max_ones = max(max_ones,right-start+1)
        return max_ones


       