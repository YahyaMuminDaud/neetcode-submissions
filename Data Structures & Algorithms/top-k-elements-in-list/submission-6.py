class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        store = {}

        for val in nums:

            if val in store:
                store[val] += 1
            else:
                store[val] = 1

        res = []
        while k > 0:

            a = max(store, key=store.get)
            res.append(a)

            del store[a]
            k -= 1

        return res
