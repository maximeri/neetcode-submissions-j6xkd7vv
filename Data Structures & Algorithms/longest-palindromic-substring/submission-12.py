class Solution:
    def longestPalindrome(self, s: str) -> str:
        # case1 middle = bab
        # case2 middle = bb
        candidates = {1: s[0]} # len : str

        def helper(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return s[l+1:r]

        res = ""
        for i in range(len(s)):
            res = max(res, helper(i, i), helper(i, i+1), key=len)

        return res

        
       
