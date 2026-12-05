from utils.decorators import timer, debug
from utils.task import Task

from itertools import product
from functools import cache


class Task5(Task):
    # Task constants
    YEAR = 2026
    TASK_NUM = 5

    def preprocess(self, data: list) -> list:
        # Remove brackets from data
        return [button[1:-1] for button in data[0]]

    @debug
    @timer(YEAR, TASK_NUM)
    def part_1(self, data: list) -> int:
        result = set()
        # Find all 3-press button combinations and test them all
        possibilities = product(data, repeat=3)
        for buttons in possibilities:
            display_value = 0
            for button in buttons:
                display_value = self.press(button, display_value)
            result.add(display_value)
        return sum(result)

    @debug
    @timer(YEAR, TASK_NUM)
    def part_2(self, data: list) -> int:
        # Keep track of found display numbers
        result = set()
        # keep track of which numbers have not been checked yet
        to_check = set()
        result.add(0)
        to_check.add(0)
        while len(to_check) != 0:
            check_now = to_check.copy()
            # Check an unchecked display number
            for possible_display in check_now:
                to_check.remove(possible_display)
                # Try every operation to see if a new number is returned
                for button in data:
                    new_display = self.press(button, possible_display)
                    if new_display <= 9999 and new_display not in result:
                        result.add(new_display)
                        to_check.add(new_display)
        return sum(result)

    @staticmethod
    def press(button: str, display: int) -> int:
        """ Microwave button operations """
        if button == "bksp":
            temp_dis = str(display)
            if len(temp_dis) == 1:
                return 0
            return int(temp_dis[:-1])
        if button == "oct":
            return int(oct(display)[2:])
        if button[0] == "*":
            return display * int(button[1:])
        if button[0] == "/":
            return display // int(button[1:])
        if button[1:3] == "->":
            return int(str(display).replace(button[0], button[3]))
        if display == 0:
            return int(button)
        else:
            return int(str(display) + button)


if __name__ == "__main__":
    # Load task
    t = Task5()

    # Run task
    t.run_all()
