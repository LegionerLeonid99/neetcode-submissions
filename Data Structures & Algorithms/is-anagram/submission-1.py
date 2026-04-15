class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
    
        counts = [0] * 26

        if len(s) != len(t):
            return False


        for i in s:
            idx = ord(i) - ord('a')
            counts[idx] += 1
        for i in t:
            idx = ord(i) - ord('a')
            counts[idx] -= 1
        
        return all(c == 0 for c in counts)


        
