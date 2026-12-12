# 6. Zigzag Conversion: Python version of 0006-zigzag-conversion.java (same approach)


class Solution:
    def convert(self, s: str, numRows: int) -> str:
        num_rows = numRows
        full_res = [""] * len(s)
        full_step = num_rows if (num_rows == 1) else (num_rows * 2) - 2
        pos = 0  # next empty slot in full_res

        # finish row 0 completely, then row 1, ...
        for r in range(num_rows):
            for i in range(len(s)):
                c = s[i]
                curr_step = i % full_step
                # going down: row = step; going up: row = steps left until the cycle ends
                curr_pos = curr_step if (curr_step < num_rows) else (full_step - curr_step)
                if curr_pos == r:
                    full_res[pos] = c
                    pos += 1
        return "".join(full_res)


if __name__ == "__main__":
    s = Solution()
    assert s.convert("PAYPALISHIRING", 3) == "PAHNAPLSIIGYIR"
    assert s.convert("PAYPALISHIRING", 4) == "PINALSIGYAHRPI"
    assert s.convert("A", 1) == "A"
    assert s.convert("AB", 1) == "AB"
    # more rows than characters
    assert s.convert("AB", 3) == "AB"
    print("6 Zigzag Conversion: all tests passed")
