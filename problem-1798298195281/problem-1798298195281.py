# Last updated: 26.12.2026, 18:16:35
1class Solution:
2    def majorityElement(self, nums: list[int]) -> int:
3        dataset = {}
4        for i in nums:
5            if i not in dataset.keys():
6                dataset[i] = 1
7            else:
8                dataset[i] += 1
9
10        return list(dataset.keys())[list(dataset.values()).index(max(dataset.values()))]