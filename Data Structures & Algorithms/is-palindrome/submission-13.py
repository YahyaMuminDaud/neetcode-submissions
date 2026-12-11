class Solution:
    def isPalindrome(self, s: str) -> bool:

        a = ""

        for val in s:

            if val.isalnum():
                a += val.lower()

        l = 0
        r = len(a) - 1

        while l < r:

            if a[l] != a[r]:
                return False
            
            l += 1
            r -=1

        return True
        