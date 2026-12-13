class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        l = 0
        r = l 
        store = set()
        res = 0
        count = 0

        
        while r < len(s):

            if s[r] in store:
                if count > res:
                    res = count
                count -= 1
                store.remove(s[l])
                l += 1 
                

            if s[r] not in store:
                store.add(s[r])
                r += 1
                count += 1
                if count > res:
                    res = count

        
        return res 

        #d v d f
        #  l   r
            
            