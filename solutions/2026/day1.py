from Table import Table
from time import time
from collections import Counter

class Day1(Table):

    def __init__(self):
        self.day = 1
        self.title = "Dusty Shed"
        self.input = self.getInput(self.day)

    def solve(self):
        start_time = time()

        ids = self.input.splitlines()
        counter = Counter(ids)

        common_ids = [int(x[0]) for x in counter.most_common(3)]
        part1 = common_ids[0] * common_ids[1] * common_ids[2]

        least_common_ids = [int(x[0]) for x in counter.most_common()[-3:]]
        part2 = least_common_ids[0] * least_common_ids[1] * least_common_ids[2]

        end_time = time()
        seconds_elapsed = end_time - start_time

        return (self.day, self.title, part1, part2, seconds_elapsed)


if __name__ == "__main__":
    day = Day1()
    day.printRow(day.headers())
    day.printRow(day.solve())
    print("")
