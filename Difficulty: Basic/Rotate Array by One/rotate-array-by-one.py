class Solution:
    def rotate(self, arr: list[int]) -> None:
        n = len(arr)
        lastElement = arr[n-1]
        for i in range(n-1,0,-1):
            arr[i]=arr[i-1]
        arr[0] = lastElement