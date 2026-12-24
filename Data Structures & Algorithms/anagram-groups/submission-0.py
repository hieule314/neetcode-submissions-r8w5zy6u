class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        U:
        Input: an array of strings
        Output: grouped list of anagrams

        P:
        Create a dictionary that maps 
        charCount to list of anagrams
        key: character frequency pattern
        value: list of words

        the idea:
        create a character count for each word
        count = [0] * 26
        => [0,0,0,0,...,0]

        ==> "eat"
        a b c d e ... t ... z
        1 0 0 0 1 ... 1 ... 0

        "tea" would also have the same 
        count array

        how to know which index to increment?
        ord() returns the numerical 
        Unicode value

        e.g: "e"
        count[ord("e") - ord("a")] += 1
        count[101 - 97] += 1
        count[4] += 1
        this means the frequency of "e" is
        increased by 1

        We want to also store the anagram in
        the dictionary
        res[tuple(count)].append(string)

        * tuple(count) - character frequency
        * res[tuple(count)] - list associated
        with that pattern]
        **Note** we use tuple because python
        lists cannot be dictionary keys because
        they are mutable. Tuples are immutable
        so we convert our count array into a
        tuple

        we start off with
        res = defaultdict(list)
        this is because if we access a key that
        DNE, we automatically create an empty
        list for it
        """
        res = defaultdict(list)

        for string in strs:
            count = [0] * 26 # 26 characters
            for char in string:
                count[ord(char) - ord("a")] += 1
            res[tuple(count)].append(string) 
        return list(res.values())         