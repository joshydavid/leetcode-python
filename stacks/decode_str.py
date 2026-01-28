class Solution:
    def decodeString(self, s):
        stack = []
        curr_num = 0
        curr_str = []
        open_bracket, close_bracket = "[", "]"

        for ch in s:
            if ch.isdigit():
                curr_num = curr_num * 10 + int(ch)
            elif ch == open_bracket:
                stack.append((curr_num, "".join(curr_str)))
                curr_num = 0
                curr_str = []
            elif ch == close_bracket:
                num, prev_str = stack.pop()
                curr_str = [prev_str + num * "".join(curr_str)]
            else:
                curr_str.append(ch)

        return "".join(curr_str)

        # Time Complexity: O(n)
        # Space Complexity: O(n)
