class Solution:
    def search(self, arr: list[int], x: int) -> int:
        # code here
        for i in range(len(arr)):
            if arr[i]==x:
                return i
        
        return -1