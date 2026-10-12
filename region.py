class Region:
    def __init__(self, perimeter_coordinates):
        if not self._validate_perimeter_coordinates(perimeter_coordinates):
            raise TypeError("Invalid perimeter_coordinates")

        self._perimeter_coordinates = perimeter_coordinates

    def _validate_perimeter_coordinates(self, perimeter_coordinates):
        return type(perimeter_coordinates) == list and sum([1 if type(i) == tuple and len(i) == 2 and type(i[0]) == int and type(i[1]) == int else 0 for i in perimeter_coordinates]) == len(perimeter_coordinates)

    # def get_perimeter_coordinates(self):
    #     return self.get_perimeter_coordinate()

    def flood_fill(self):
        # get min and max y values 
        all_perimeter_coordinate_y_values = list(map(lambda coord: coord[1], self._perimeter_coordinates))

        min_y = min(all_perimeter_coordinate_y_values)
        max_y = max(all_perimeter_coordinate_y_values)

        all_coordinates = self.get_all_perimeter_coordinates()

        for y in range(min_y, max_y):
            # TODO: go down the row and fill the area
            print(y)

        return all_coordinates


    """
    given the self._perimeter_coordinates, we will be getting all the points
        ..........
        .0........
        ......2...
        ..1.......
        ..........
    
    for example, if perimeter coordinates gives the points marked with 
    numbers, this function creates the full perimeter, the points marked with X
        ..........
        .0XXXX....
        .X...X2...
        ..1XX.....
        ..........
    """
    def get_all_perimeter_coordinates(self):
        all_perimeter_coordinates = [self._perimeter_coordinates[0]]

        for next_coordinate in self._perimeter_coordinates[1:] + [self._perimeter_coordinates[0]]:
            last_coordinate = all_perimeter_coordinates[-1]

            all_perimeter_coordinates += self._interpolate_coordinates(
                last_coordinate, next_coordinate
            )[1:]

        return all_perimeter_coordinates

    def _interpolate_coordinates(self, start, end):
        x1, y1 = start
        x2, y2 = end

        points = []

        dx = abs(x2 - x1)
        dy = abs(y2 - y1)

        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1

        error = dx - dy

        while True:
            points.append((x1, y1))

            if x1 == x2 and y1 == y2:
                break

            e2 = 2 * error

            if e2 > -dy:
                error -= dy
                x1 += sx

            if e2 < dx:
                error += dx
                y1 += sy

        return points