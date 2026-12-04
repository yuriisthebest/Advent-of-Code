from utils.decorators import timer, debug_shape
from utils.task import Task


class Task4(Task):
    # Task constants
    YEAR = 2026
    TASK_NUM = 4

    @debug_shape
    @timer(YEAR, TASK_NUM)
    def part_1(self, data: list) -> int:
        result = 0
        for line in data:
            # Check for possible instruction lengths if that many instructions could be sufficient
            for pattern_length in range(1, len(line) + 1):
                valid = True
                for i in range(pattern_length):
                    # Check which characters appear on each index of the pattern length
                    #  so for index 2 with an pattern length of 3, check the set of characters with index 2, 5, 8
                    match = set([char for j, char in enumerate(line) if j % pattern_length == i and char is not "?"])
                    if len(match) > 1:
                        valid = False
                        break
                if valid:
                    result += pattern_length
                    break
        return result

    @debug_shape
    @timer(YEAR, TASK_NUM)
    def part_2(self, data: list) -> int:
        # Create one big code to solve the task
        barcode = "".join(data)
        return self.part_1([barcode])


if __name__ == "__main__":
    # Load task
    t = Task4()

    # Run task
    t.run_all()
