class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        x = str(x)
        if len(x) == 0:
            return True

        res = []

        left, right = 0, len(x) - 1

        for char in range(len(x)):
            while left <= right:
                if x[left] == x[right]:
                    left += 1
                    right -= 1
                    continue
                else:
                    return False

        return True

