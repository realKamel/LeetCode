class Solution:
    INT_MAX = 2**31 - 1
    INT_MIN = -(2**31)

    def reverse(self, x: int) -> int:
        if x == 0:
            return x

        result = 0
        isNegative = x < 0

        if isNegative:
            x = -x

        while x > 0:
            result *= 10
            x, digit = divmod(x, 10)
            result += digit
            if result > self.INT_MAX:
                return 0

        if isNegative:
            return -result
        return result


print(Solution().reverse(123))
print(Solution().reverse(-123))
print(Solution().reverse(120))
