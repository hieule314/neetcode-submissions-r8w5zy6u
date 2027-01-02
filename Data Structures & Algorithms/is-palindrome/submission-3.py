class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        U:
        Input: A string s
        Output: boolean t/f
        # ignores al

        P:
        We can use two pointer approach, 
        left = 0, right = len(s) - 1
        while left < right:

        We also need a helper function to change 

        """
        left = 0
        right = len(s) - 1

        while left < right:
            while left < right and not self.alphaNum(s[left]):
                left += 1
            while right > left and not self.alphaNum(s[right]):
                right -= 1
            # edge case if both left and right are not same, false
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True
            
            

    def alphaNum(self, char): # if alpha numeric
        return (ord('A') <= ord(char) <= ord('Z') or
                ord('a') <= ord(char) <= ord('z') or
                ord('0') <= ord(char) <= ord('9'))
        