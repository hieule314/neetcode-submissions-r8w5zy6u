class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        # U: 
        # input: given an integer array nums
        # output: boolean t/f

        # P: 
        # we can initalize an empty array and append a number we have not seen yet
        # loop through array and use an if to see if its in our result array, we return True
        # otherwise false

        result = []
        for num in nums:
            if num in result:
                return True
            result.append(num)
        return False