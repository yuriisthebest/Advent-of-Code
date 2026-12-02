from utils.decorators import timer, debug_shape
from utils.task import Task


class Task2(Task):
    # Task constants
    YEAR = 2026
    TASK_NUM = 2

    @debug_shape
    @timer(YEAR, TASK_NUM)
    def part_1(self, data) -> int:
        result = 0
        current = 0
        pattern = "roygbv"
        line = data[0]
        for char in line:
            for i, pattern_value in enumerate(pattern):
                if pattern_value == char:
                    steps = (i - current) % 6
                    current += steps % 6
                    if steps == 0:
                        steps = 6
                    result += steps
                    break
        return result

    @debug_shape
    @timer(YEAR, TASK_NUM)
    def part_2(self, data: list) -> int:
        ordered = self.sort(data[0])
        return self.part_1([ordered])

    @staticmethod
    def count(data: str) -> dict:
        count = {}
        for char in data:
            if char not in count:
                count[char] = 0
            count[char] += 1
        return count

    def sort(self, data: str) -> str:
        counted = self.count(data)
        return "".join([char * counted[char] for char in "rvbgyo" if char in counted])


if __name__ == "__main__":
    # Load task
    t = Task2()

    # Run task
    t.run_all()
