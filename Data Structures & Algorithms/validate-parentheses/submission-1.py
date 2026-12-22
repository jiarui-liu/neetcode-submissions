class Solution:
    def isValid(self, s: str) -> bool:
        record = []
        for i in s:
            if i in ["(", "[", "{"]:
                record.append(i)
            elif i == ")" and len(record) >= 1 and record[-1] == "(":
                record.pop()
            elif i == "]" and len(record) >= 1 and record[-1] == "[":
                record.pop()
            elif i == "}" and len(record) >= 1 and record[-1] == "{":
                record.pop()
            else:
                record.append(i)
        return len(record) == 0