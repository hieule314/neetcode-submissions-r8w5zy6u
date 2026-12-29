class Solution:

    """
    U:
    Input:
    Output:


    P:
    For encoding, we start each string with two delimeters;
    first is an integer and second is a delimeter; #
    integer is the length of the string
    """
    # encode --> combine all strings to one string O(n)
    def encode(self, strs: List[str]) -> str:
        res = ""
        for string in strs:
            # convert to string because
            res += str(len(string)) + "#" + string # our format; two delimeters first is int then # then string
        return res

    # decode --> separate the combined string and separate them into their original string ["neetcode"] -->
    # ["neet", "code"] O(n)
    def decode(self, s: str) -> List[str]:
        res = []
        index = 0

        while index < len(s):
            j = index
            while s[j] != "#":
                j += 1
            length = int(s[index:j]) # not including index j
            res.append(s[j + 1 : j + 1 + length] )
            index = j + 1 + length
        return res
