class Solution:
    def longestPalindrome(self, s: str) -> str:
        # if len(s) == 1:
        #     return s

        # if len(s) == 2 and s[0] == s[1]:
        #     return s
        # case1 middle = bab
        # case2 middle = bb
        candidates = {1: s[0]} # len : str

        def helper(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return s[l+1:r]

        for i in range(len(s)):
            if i - 1 >= 0 and i + 1 < len(s) and s[i-1] == s[i+1]:
                string = helper(i-1, i+1)
                candidates[len(string)] = string
                    
            if i + 1 < len(s) and s[i] == s[i+1]:
                string = helper(i, i+1)
                candidates[len(string)] = string

        return candidates[max(candidates)]

        
       
