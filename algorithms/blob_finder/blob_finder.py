img = [
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 1, 1, 0, 0, 1, 0, 1, 1],
    [0, 1, 1, 1, 1, 0, 1, 1, 1, 0],
    [0, 1, 1, 1, 0, 0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 1, 1, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 1, 1, 1, 0, 0, 0, 0],
    [0, 0, 0, 1, 1, 1, 0, 0, 0, 0],
]


class LineMatch:
    def __init__(self, start_x: int, end_x: int, y: int):
        self.start_x = start_x
        self.end_x = end_x
        self.y = y
        self.blob_id: int = -1

    def is_connected(self, other: "LineMatch") -> bool:
        return abs(self.y - other.y) == 1 and any(
            x in other.x_positions() for x in self.x_positions()
        )

    def x_positions(self) -> list[int]:
        return list(range(self.start_x, self.end_x + 1))

    def pixels(self) -> int:
        return self.end_x - self.start_x + 1

    def x_weight(self) -> float:
        return sum(range(self.start_x, self.end_x + 1)) / self.pixels()


class Blob:
    def __init__(self, id: int):
        self.id = id
        self.line_matches: list[LineMatch] = []

    def add_line_match(self, line_match: LineMatch):
        self.line_matches.append(line_match)
        line_match.blob_id = self.id

    def add_lines_matches(self, line_matches: list[LineMatch]):
        for lm in line_matches:
            self.add_line_match(lm)

    def combine_from_other(self, other: "Blob"):
        for lm in other.line_matches:
            self.add_line_match(lm)
        other.line_matches = []

    def x_weight(self) -> float:
        return sum(lm.x_weight() for lm in self.line_matches) / len(self.line_matches)

    def y_weight(self) -> float:
        return sum(lm.y for lm in self.line_matches) / len(self.line_matches)

    def centroid(self) -> tuple[float, float]:
        return self.x_weight(), self.y_weight()

    def __str__(self):
        return f"Blob {self.id} with {len(self.line_matches)} lines ({sum(lm.pixels() for lm in self.line_matches)} pixels). Center: {self.centroid()}"


prev_line_matches: list[LineMatch] = []
blobs: list[Blob] = []

for y, row in enumerate(img):
    current_line_matches: list[LineMatch] = []

    # create line matches for current row
    for i, pixel in enumerate(row):
        if pixel == 1:
            if not current_line_matches or current_line_matches[-1].end_x != i - 1:
                current_line_matches.append(LineMatch(i, i, y))
            else:
                current_line_matches[-1].end_x = i

    # connect current line matches to previous line matches
    for lm in current_line_matches:
        connected_blobs = set()
        for prev_lm in prev_line_matches:
            if lm.is_connected(prev_lm):
                if prev_lm.blob_id != -1:
                    connected_blobs.add(prev_lm.blob_id)

        if not connected_blobs:
            # create new blob
            new_blob = Blob(id=len(blobs) + 1)
            new_blob.add_line_match(lm)
            blobs.append(new_blob)
        else:
            # pick any connected blob as the main blob
            main_blob = next(b for b in blobs if b.id == next(iter(connected_blobs)))
            main_blob.add_line_match(lm)

            # merge other blobs into main_blob
            for blob_id in connected_blobs:
                if blob_id != main_blob.id:
                    other_blob = next(b for b in blobs if b.id == blob_id)
                    main_blob.combine_from_other(other_blob)
                    blobs.remove(other_blob)

    prev_line_matches = current_line_matches

for blob in blobs:
    print(blob)
