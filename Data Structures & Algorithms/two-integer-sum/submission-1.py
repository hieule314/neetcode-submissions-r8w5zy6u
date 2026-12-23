class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """"
        U: 
        Input: array of integers and a integer as our target
        Output: array of indices of two numbers that add up to 
        the target

        P:
        We can use a hashmap that tracks i = index, n = number
        We should also setup finding the difference of the 
        target - current number and add it into our hashmap so that
        if we find the difference in the next iteration, 
        we found our two numbers
        If we found the difference in our hashmap, we can return it as 
        an array [hash[diff], i] this will return the index of
        the first number we found and index of the other number that 
        adds up to our target
        Otherwise, we can set the hash[diff] = i
        """

        hash = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in hash:
                return [hash[diff], i]
            hash[n] = i




