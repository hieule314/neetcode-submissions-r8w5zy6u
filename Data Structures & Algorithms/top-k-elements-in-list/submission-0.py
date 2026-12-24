class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        U:
        Input: array of integers and integer k which represents the most frequent elements in the array
        Output: and array of the most frequent elements

        if k = 2, it is asking for the two most frequent elements

        P:
        Create a dictionary that maps each number
        to its frequency
        key: number
        value: frequency of that number
        e.g:
        nums = [1,1,1,2,2,3], k = 2
        count = {1:3, 2:2, 3:1}

        idea:
        use bucket sort where 
        index represents frequency
        value is list of numbers that appear that many times
        freq = [[] for i in range(len(nums) + 1)]

        index: 0 1 2 3 4 5 6
        freq = [[], [3], [2], [1], [], [], []]
        len(nums) + 1 bc we include 0 as well

        to populate our buckets, we iterate key and value
        pairs in our dictionary

        for n, c in count.items():
            freq[c].append(num)
        num = number
        c = frequency

        e.g:
        number 1 appears 3 times
        freq[3].append(1)

        now we have our buckets organized by frequency,
        now iterate backwards through frequency because
        the highest frequencies are at the front
        and lowest are at the back
        < --            -- >
        low freq        high freq

        append each number to our result until we have k
        elements, then return res
        """

        count = {}
        freq = [[] for i in range(len(nums) + 1)]
        res = []

        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        for num, c in count.items():
            freq[c].append(num)

        for i in range(len(freq) -1, 0, -1):  # start, stop, end
            for n in freq[i]:
                res.append(n)
                if len(res) == k: # stop at k length, FOUND k frequent elems
                    return res
        

            
        