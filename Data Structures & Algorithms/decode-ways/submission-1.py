class Solution:
    def numDecodings(self, s: str) -> int:
        # 0 must be 10 or 20
        # 1 or 2 must be on 0's left
        # Expand till over 26
        # 112 
        #     1
        #    / \
        #   1   12
        if s[0] == "0":
            return 0

        n = len(s)
        cache = [-1] * (n + 1)

        def dfs(i):
            if cache[i] != -1:
                return cache[i]

            if i == n:
                return 1
           
            if s[i] == "0":
                return 0

            res = dfs(i+1)

            if i + 1 < n and int(s[i:i+2]) <= 26:
                res += dfs(i+2)

            cache[i] = res
            
            return cache[i]

        return dfs(0)


        
       


