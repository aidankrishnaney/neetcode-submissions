class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0 or len(s) == 1: 
            return len(s)
        
        left = 0
        right = 0
        cur_max = 0 
        seen = set()

        while right < len(s): 
            if s[right] in seen: 
                cur_max = max(cur_max, right - left)
                seen.remove(s[left])
                left += 1
            else: 
                seen.add(s[right])
                right += 1

        cur_max = max(cur_max, len(seen))
        return cur_max


           
