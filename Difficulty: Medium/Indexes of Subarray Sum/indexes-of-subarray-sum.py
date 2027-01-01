class Solution:
    def subarraySum(self, arr: list[int], target: int) -> list[int]:
        sum = 0
        mpp = {}
        mpp[0] = 0
        n = len(arr)
        for i in range(n):
            sum += arr[i]
            if sum - target in mpp:
                return [mpp[sum-target] + 1,i+1]
            if sum not in mpp:
                mpp[sum] = i+1
        return [-1]
        # Prefixsum