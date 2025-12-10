class LineMatch:
    def __init__(self, start_x: int, end_x: int, y: int):
        self.start_x = start_x
        self.end_x = end_x
        self.y = y
        self.blob_id: int = -1

    def is_connected(self, other: "LineMatch") -> bool:
        # Connected if lines are adjacent in y and x ranges overlap
        if abs(self.y - other.y) != 1:
            return False
        return not (self.end_x < other.start_x or self.start_x > other.end_x)

    def pixels(self) -> int:
        return self.end_x - self.start_x + 1

    def x_weight(self) -> float:
        return (self.start_x + self.end_x) / 2  # average of start and end


class Blob:
    def __init__(self, id: int):
        self.id = id
        self.line_matches: list[LineMatch] = []

    def add_line_match(self, line_match: LineMatch):
        self.line_matches.append(line_match)
        line_match.blob_id = self.id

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


class BlobFinder:
    def __init__(self, img: list[list[int]]):
        self.img = img
        self.blobs: list[Blob] = []

    def find_blobs(self):
        prev_line_matches: list[LineMatch] = []

        for y, row in enumerate(self.img):  # use self.img
            current_line_matches: list[LineMatch] = []

            # create line matches for current row
            for i, pixel in enumerate(row):
                if pixel == 1:
                    if (
                        not current_line_matches
                        or current_line_matches[-1].end_x != i - 1
                    ):
                        current_line_matches.append(LineMatch(i, i, y))
                    else:
                        current_line_matches[-1].end_x = i

            # connect current line matches to previous line matches
            for lm in current_line_matches:
                connected_blobs = {
                    prev_lm.blob_id
                    for prev_lm in prev_line_matches
                    if lm.is_connected(prev_lm) and prev_lm.blob_id != -1
                }

                if not connected_blobs:
                    # create new blob
                    new_blob = Blob(id=len(self.blobs) + 1)
                    new_blob.add_line_match(lm)
                    self.blobs.append(new_blob)
                else:
                    # pick one as main blob
                    main_blob_id = min(connected_blobs)
                    main_blob = next(b for b in self.blobs if b.id == main_blob_id)
                    main_blob.add_line_match(lm)

                    # merge other blobs into main_blob
                    for blob_id in connected_blobs:
                        if blob_id != main_blob.id:
                            other_blob = next(b for b in self.blobs if b.id == blob_id)
                            main_blob.combine_from_other(other_blob)
                            self.blobs.remove(other_blob)

            prev_line_matches = current_line_matches

    def print_blobs(self):
        for blob in self.blobs:
            print(blob)


if __name__ == "__main__":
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

    blob_finder = BlobFinder(img)
    blob_finder.find_blobs()
    blob_finder.print_blobs()
