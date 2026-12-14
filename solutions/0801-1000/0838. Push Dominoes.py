class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        result = list(dominoes)
        previous_index, previous_force = -1, "L"
        for index in range(len(dominoes) + 1):
            force = dominoes[index] if index < len(dominoes) else "R"
            if force == ".":
                continue
            if previous_force == force:
                for j in range(previous_index + 1, index):
                    result[j] = force
            elif previous_force == "R" and force == "L":
                left, right = previous_index + 1, index - 1
                while left < right:
                    result[left] = "R"
                    result[right] = "L"
                    left += 1
                    right -= 1
            previous_index, previous_force = index, force
        return "".join(result)
