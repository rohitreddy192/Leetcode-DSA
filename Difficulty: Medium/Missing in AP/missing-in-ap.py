class Solution:
    def findMissing(self, arr):
        n = len(arr)

        if n == 2:
            return arr[1] + (arr[1] - arr[0])

        diff = (arr[-1] - arr[0]) // n

        low, high = 0, n - 1

        while low <= high:
            mid = (low + high) // 2

            expected = arr[0] + mid * diff

            if arr[mid] == expected:
                low = mid + 1
            else:
                high = mid - 1

        return arr[0] + low * diff