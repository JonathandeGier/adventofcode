from Table import Table
from time import time
from collections import Counter

SEQUENCE = 'roygbv'
NEXT = {
    'r': 'v',
    'o': 'r',
    'y': 'o',
    'g': 'y',
    'b': 'g',
    'v': 'b',
}

class Day2(Table):

    def __init__(self):
        self.day = 2
        self.title = "Fulminating Farmland"
        self.input = self.getInput(self.day)

    def solve(self):
        start_time = time()

        current_waypoint = 0
        distance_traveled = 0

        for instruction in self.input.strip():
            target = SEQUENCE.index(instruction)
            if target > current_waypoint:
                distance = target - current_waypoint
            else:
                distance = len(SEQUENCE) - current_waypoint + target

            current_waypoint = target
            distance_traveled += distance

        part1 = distance_traveled

        counter = Counter(self.input.strip())
        
        current_waypoint = 0
        distance_traveled = 0

        while counter.total() > 0:
            current_char = SEQUENCE[current_waypoint]

            if counter.get(current_char) > 0:
                distance_traveled += len(SEQUENCE)
                counter.subtract(current_char)
                continue

            skips = 1
            best_next_char = NEXT[current_char]
            while counter.get(best_next_char, 0) <= 0:
                best_next_char = NEXT[best_next_char]
                skips += 1

            target = SEQUENCE.index(best_next_char)

            distance_traveled += len(SEQUENCE) - skips
            current_waypoint = target
            counter.subtract(best_next_char)


        # ... < x < 6265
        part2 = distance_traveled

        end_time = time()
        seconds_elapsed = end_time - start_time

        return (self.day, self.title, part1, part2, seconds_elapsed)


if __name__ == "__main__":
    day = Day2()
    day.printRow(day.headers())
    day.printRow(day.solve())
    print("")
