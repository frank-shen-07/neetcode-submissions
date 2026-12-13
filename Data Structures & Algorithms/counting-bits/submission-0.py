class Solution:
    def countBits(self, n: int) -> List[int]:
        new_list = []

        for i in range(0, n + 1):
            count = 0
            for j in range(32):
                if (i >> j) & 1:
                    count += 1
                else:
                    continue

            new_list.append(count)

        return new_list



        