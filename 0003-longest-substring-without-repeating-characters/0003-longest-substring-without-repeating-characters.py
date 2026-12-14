class Solution(object):
    def lengthOfLongestSubstring(self, s):
        left =0
        right =0
        n =len(s)
        hash_map ={}
        max_len =0
     
        while right< n:

            if s[right] in hash_map:
                if hash_map[s[right]]>=left:
                    left = hash_map[s[right]]+1
            hash_map[s[right]] =right
            max_len = max(max_len,right-left+1)
            right +=1
        return max_len
        
        
        