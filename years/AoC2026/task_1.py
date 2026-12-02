from utils.decorators import timer, debug_shape
from utils.task import Task


class Task1(Task):
    # Task constants
    YEAR = 2026
    TASK_NUM = 1

    def three_common_values(self, data: list, least_common: bool = False):
        # Maintain a record how often each number appears
        result = {}
        for line in data:
            num = int(line)
            if num not in result:
                result[num] = 0
            result[num] += 1
        # Sort the keys based on their value
        new = sorted(result, key=lambda x: result[x], reverse=not least_common)
        # Take the three most common values
        return new[0] * new[1] * new[2]

    @debug_shape
    @timer(YEAR, TASK_NUM)
    def part_1(self, data: list) -> int:
        return self.three_common_values(data)

    @debug_shape
    @timer(YEAR, TASK_NUM)
    def part_2(self, data: list) -> int:
        return self.three_common_values(data, least_common=True)


if __name__ == "__main__":
    # Load task
    t = Task1()

    # Run task
    t.run_all()
