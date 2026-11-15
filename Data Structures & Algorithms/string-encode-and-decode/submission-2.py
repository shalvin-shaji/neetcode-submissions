class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        return "".join([f"{len(x)}#{x}" for x in strs])

    def decode(self, s: str) -> List[str]:
        strs = []
        len_curr = ""
        len_curr_int = 0
        string_left = s
        while string_left:
            for index, current_char in enumerate(string_left):
                if current_char == "#":
                    len_curr_int = int(len_curr)
                    len_curr = ""
                    strs.append(string_left[index+1: index+len_curr_int+1])
                    string_left = string_left[index+len_curr_int+1:]
                    break
                else:
                    len_curr += current_char
        return strs

