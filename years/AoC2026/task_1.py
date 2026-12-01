from utils.decorators import timer, debug_shape
from utils.task import Task


class Task1(Task):
    # Task constants
    YEAR = 2026
    TASK_NUM = 1

    @debug_shape
    @timer(YEAR, TASK_NUM)
    def part_1(self, data: list) -> int:
        # Maintain a record how often each number appears
        result = {}
        for line in data:
            num = int(line)
            if num not in result:
                result[num] = 0
            result[num] += 1
        # Sort the keys based on their value
        new = sorted(result, key=lambda x: result[x], reverse=True)
        # Take the three most common values
        return new[0] * new[1] * new[2]

    @debug_shape
    @timer(YEAR, TASK_NUM)
    def part_2(self, data: list) -> int:
        # Maintain a record how often each number appears
        result = {}
        for line in data:
            num = int(line)
            if num not in result:
                result[num] = 0
            result[num] += 1
        # Sort the keys based on their value
        new = sorted(result, key=lambda x: result[x], reverse=False)
        # Take the three least common values
        return new[0] * new[1] * new[2]


if __name__ == "__main__":
    # Load task
    t = Task1()

    # Run task
    t.run_all()
