class Solution:

    def encode(self, strs: List[str]) -> str:
        code_list = []
        for word in strs:
            length = (len(word))
            codes = str(length) + "#" + word
            code_list.append(codes)

        final_code = ""
        for code in code_list:
            final_code += code

        return final_code 

    def decode(self, s: str) -> List[str]:
        results = []
        i = 0
        while i < len(s):
            j  = i
            while s[j] != "#":
                 j += 1
            length = int(s[i:j])
            word_start = j + 1
            word_end = word_start + length
            word = s[word_start:word_end]
            results.append(word)

            i = word_end
        return results
