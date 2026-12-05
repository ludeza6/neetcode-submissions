class Solution:

    

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return None
        elif strs == [""]:
            return ""

        return " ".join(strs)

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        elif s == "":
            return [""]

        return s.split(" ")