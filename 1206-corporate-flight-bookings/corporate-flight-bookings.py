class Solution:
    def corpFlightBookings(self, bookings: List[List[int]], n: int) -> List[int]:
        ans = [0] * n

        for st, end, seats in bookings:
            # print(st, end, seats)
            ans[st - 1] += seats
            # print(ans)
            if end < n:
                ans[end] -= seats
            # print(ans)

        for i in range(1, n):
            ans[i] += ans[i - 1]

        return ans