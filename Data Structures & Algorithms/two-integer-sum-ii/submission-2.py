class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        one = 0
        two = len(numbers) - 1

        while one < two:
            result = numbers[one] + numbers[two]
            if result == target:
                return [one + 1, two + 1]
            elif result < target:
                one += 1
            else:
                two -= 1
        