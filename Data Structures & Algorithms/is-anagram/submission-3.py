class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # U: 
        # Input: Two strings s and t
        # Output: boolean T/F

        # P:
        # Anagram = same characters, each character appears same number of time
        # I am thinking we can have a hashmap for each string and loop through assign each char to 1 
        # if we first seen it and +1 if it appears again
        # in the end we can see if hashmapS == hashmapT

        # missed this but also check edge case
        if len (s) != len(t):
            return False

        hashmapS = {}
        hashmapT = {}

        for char in range(len(s)):
            hashmapS[s[char]] = 1 + hashmapS.get(s[char], 0)
            hashmapT[t[char]] = 1 + hashmapT.get(t[char], 0)
        return hashmapS == hashmapT

            