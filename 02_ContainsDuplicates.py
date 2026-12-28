# Approach: Hash Set
# Time Complexity: O(n)
# Space Complexity: O(n)


class Solution(object):
    def containsDuplicate(self, nums):
        marked = set()
        for i in nums:
            if i in marked:
                return True
            marked.add(i)
        return False


# Set is used instead of list, when repeatedly checking if an element exists.
