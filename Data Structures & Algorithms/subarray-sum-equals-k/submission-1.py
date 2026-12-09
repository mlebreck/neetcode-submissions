class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0
        balance = 0
        seen = {0 : 1}
        
        for x in nums:
            balance += x
            count += seen.get(balance - k, 0)
            seen[balance] = seen.get(balance, 0) + 1
        return count