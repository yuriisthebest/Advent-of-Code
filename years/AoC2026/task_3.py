from utils.decorators import timer, debug_shape
from utils.task import Task


class Task3(Task):
    # Task constants
    YEAR = 2026
    TASK_NUM = 3

    @debug_shape
    @timer(YEAR, TASK_NUM)
    def part_1(self, data: list) -> int:
        result = 0
        # Check all points as the top-left corner of a potential square
        for i, line in enumerate(data):
            for j, char in enumerate(line):
                if char == "#":
                    # Check all possible sizes square with this specific top-left corner
                    for x in range(1, len(data) - max([i, j])):
                        if data[i + x][j + x] == "#" and data[i + x][j] == "#" and data[i][j + x] == "#":
                            result += 1
        return result

    @debug_shape
    @timer(YEAR, TASK_NUM)
    def part_2(self, data: list) -> int:
        result = 0
        # Check all points as a top-left reference point of potential squares
        for i, line in enumerate(data):
            for j, _ in enumerate(line):
                # Check possible sizes squares
                for x in range(0, len(data) - max([i, j])):
                    # Check all possible rotational offsets of this square
                    for offset in range(0, x):
                        # Offsets only change the position of each point in a single dimension
                        if (data[i][j + offset] == "#"
                            and data[i + x][j + x - offset] == "#"
                            and data[i + x - offset][j] == "#"
                            and data[i + offset][j + x] == "#"):
                            result += 1
        return result


if __name__ == "__main__":
    # Load task
    t = Task3()

    # Run task
    t.run_all()
