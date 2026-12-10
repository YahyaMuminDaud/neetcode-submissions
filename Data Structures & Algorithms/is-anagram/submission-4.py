class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        store = {}
        store2 = {}

        for val in s:

            if val in store:
                store[val] += 1
            else:
                store[val] = 1

        for val in t:

            if val in store2:
                store2[val] += 1
            else:
                store2[val] = 1

        return store == store2