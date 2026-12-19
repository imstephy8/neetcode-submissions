class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for word in strs:
            result += str(len(word)) + "#" + word
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            # find the '#' that ends the length number
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])

            # the word starts right after '#'
            start = j + 1
            word = s[start:start + length]
            result.append(word)

            # jump to the start of the next length number
            i = start + length
        return result