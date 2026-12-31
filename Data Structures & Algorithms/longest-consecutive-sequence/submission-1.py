class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        U:
        Input: array of integers
        Output: number of the longest consecutive sequence

        P:
        The idea is to go through the array and check each num if the left number exists
        if it does, that indicates that it is the start of a sequence
        initialize longest to 0

        we also need to have a set called numSet and check if number exists is in the set
        , if (n - 1) DNE in the the set, we know that that is the start and so we
        initialize length to 0

        and continue while (n + length) in numSet:
        length += 1
        then we update longest like:
        longest = max(length, longest)
        return longest
        """

        numSet = set(nums)
        longest = 0
        for num in numSet:
            if (num - 1) not in numSet:
                length = 0
                while (num + length) in numSet:
                    length += 1
                longest = max(length, longest)
        return longest