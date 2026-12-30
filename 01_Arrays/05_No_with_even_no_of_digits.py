class Solution(object):
    def findNumbers(self, nums):
        flag = 0
        for num in nums:
            if len(str(num)) % 2 == 0:
                flag += 1
        return flag


# Time complexity: O(n × d), where n is the number of elements and d is the number of digits per element
