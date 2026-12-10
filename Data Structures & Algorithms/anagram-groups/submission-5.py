class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        

        store = {}

        for val in strs:

            a = ''.join(sorted(val))
            
            if a in store:
                store[a].append(val)
            else:
                store[a] = [val]

        res = []

        for key, val in store.items():

            res.append(val)

        return res