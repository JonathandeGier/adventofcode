from Table import Table
from time import time

import cv2
from numpy import asarray

TREE = '#'
SQUARE_TREE = 'O'

class Day3(Table):

    def __init__(self):
        self.day = 3
        self.title = "Foggy Forest"
        self.input = self.getInput(self.day)

        self.map = {}

        self.make_visuals = __name__ == "__main__"
        self.video = None
        self.fps = 30

    def solve(self):
        start_time = time()

        forest_size = 0
        for y, line in enumerate(self.input.splitlines()):
            forest_size = len(line)
            for x, val in enumerate(line):
                if val == TREE:
                    self.map[x, y] = TREE

        if self.make_visuals:
            img = self.image([])
            img.save(self.visual_path('forest.png'))

            self.video = cv2.VideoWriter(self.visual_path('part1.mp4'), cv2.VideoWriter_fourcc(*'mp4v'), self.fps, img.size)
            for _ in range(self.fps * 3):
                self.video.write(cv2.cvtColor(asarray(img), cv2.COLOR_BGR2RGB))

        part1 = 0
        part2 = 0
        square_trees = []
        for square_y in range(forest_size):
            for square_x in range(1, forest_size):
                for corner1 in self.map.keys():

                    corner2 = (corner1[0] + square_x, corner1[1] + square_y)
                    corner3 = (corner2[0] - square_y, corner2[1] + square_x)
                    corner4 = (corner3[0] - square_x, corner3[1] - square_y)

                    is_square = True
                    for other_corner in (corner2, corner3, corner4):
                        if other_corner not in self.map:
                            is_square = False
                            break

                    if is_square:
                        part2 += 1
                        if square_y == 0:
                            part1 += 1

                        if self.make_visuals:
                            square_trees.append(corner1)
                            square_trees.append(corner2)
                            square_trees.append(corner3)
                            square_trees.append(corner4)

                            img = self.image(square_trees)
                            self.video.write(cv2.cvtColor(asarray(img), cv2.COLOR_BGR2RGB))

            if square_y == 0 and self.make_visuals:
                img = self.image(square_trees)
                img.save(self.visual_path('part1.png'))
                for _ in range(self.fps * 3):
                    self.video.write(cv2.cvtColor(asarray(img), cv2.COLOR_BGR2RGB))



        if self.make_visuals:
            img = self.image(square_trees)
            img.save(self.visual_path('part2.png'))
            for _ in range(self.fps * 3):
                self.video.write(cv2.cvtColor(asarray(img), cv2.COLOR_BGR2RGB))

            self.video.release()
            cv2.destroyAllWindows()

        end_time = time()
        seconds_elapsed = end_time - start_time

        return (self.day, self.title, part1, part2, seconds_elapsed)

    def image(self, square_trees):
        data = self.map.copy()
        for pos in square_trees:
            data[pos] = SQUARE_TREE

        return self.image_map(data, {TREE: (0, 255, 0), SQUARE_TREE: (255, 255, 255)}, scale=5, padding=1)


if __name__ == "__main__":
    day = Day3()
    day.printRow(day.headers())
    day.printRow(day.solve())
    print("")
