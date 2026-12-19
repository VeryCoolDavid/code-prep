class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        res = []
        comb = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz"
        }

        def dfs(i, curstack):
            if len(curstack) == len(digits):
                res.append(curstack)
                return
            for c in comb[digits[i]]:
                dfs(i+1, curstack + c)
        if digits:
            dfs(0,"")
        return res